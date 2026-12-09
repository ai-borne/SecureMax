"""S7: the Playwright tier reaches only public addresses.

Real Chromium against a local hostile server. Every browser request goes
through the pinning proxy, so navigation, redirects, sub-resources, page
JavaScript and WebSockets to internal addresses are refused; service workers
and non-proxied WebRTC UDP are switched off.

Service workers cannot be exercised end to end here: they need a secure
context and headless Chromium ignores --unsafely-treat-insecure-origin-as-secure,
so the launch settings are asserted directly instead.
"""

import asyncio
import logging
import time
from unittest.mock import AsyncMock, MagicMock, patch

import pytest

from scraper import browser_proxy, sources, url_guard
from tests.ssrf_fixtures import (
    FAKE_PUBLIC_IP,
    PRIVATE_IP,
    PRIVATE_NAME,
    PUBLIC_HOST,
    HostileServer,
    fake_resolver,
    remap_public,
)

PUBLIC = f"http://{PUBLIC_HOST}"
ARTICLE = (
    "<article><h2>Warehouse burglary</h2><a href='https://news.example.com/a'>read</a></article>"
)


def _hostile_page(srv: HostileServer) -> str:
    internal = srv.internal
    return f"""<html><body>{ARTICLE}
<img src="{internal}/img">
<img src="http://{PRIVATE_NAME}/img-docker">
<img src="{PUBLIC}/public-img">
<iframe src="{internal}/iframe"></iframe>
<script>
fetch('{internal}/js', {{method: 'POST', mode: 'no-cors', body: 'x'}}).catch(() => {{}});
fetch('http://169.254.169.254/latest/meta-data/', {{mode: 'no-cors'}}).catch(() => {{}});
try {{ new WebSocket('ws://127.0.0.1:{srv.ws_port}/'); }} catch (e) {{}}
const pc = new RTCPeerConnection({{iceServers: [{{urls: 'stun:127.0.0.1:{srv.udp_port}'}}]}});
pc.createDataChannel('x');
pc.createOffer().then((o) => pc.setLocalDescription(o));
</script>
<script src="{PUBLIC}/slow.js"></script>
</body></html>"""


def _slow_js(srv: HostileServer):
    time.sleep(2)  # holds DOMContentLoaded so the async requests above get sent
    return 200, {"Content-Type": "text/javascript"}, ""


@pytest.fixture
def hostile(monkeypatch):
    srv = HostileServer()
    srv.routes.update(
        {
            "/page": lambda s: (200, {}, _hostile_page(s)),
            "/plain": lambda s: (200, {}, ARTICLE),
            "/slow.js": _slow_js,
            "/public-img": lambda s: (200, {"Content-Type": "image/gif"}, ""),
            "/redir": lambda s: (302, {"Location": f"{s.internal}/landed"}, ""),
            "/meta": lambda s: (
                200,
                {},
                f"<meta http-equiv='refresh' content='0;url={s.internal}/landed'>{ARTICLE}"
                "<script src='/slow.js'></script>",
            ),
        }
    )
    srv.start()
    srv.dialled = []
    target = remap_public(srv, srv.dialled)
    monkeypatch.setattr(
        url_guard, "_getaddrinfo", fake_resolver({PUBLIC_HOST}, {PRIVATE_NAME: PRIVATE_IP})
    )
    original = browser_proxy.open_connection

    async def connect(host, port, *args, **kwargs):
        host, port = target(host, port)
        return await original(host, port, *args, **kwargs)

    monkeypatch.setattr(browser_proxy, "open_connection", connect)
    yield srv
    srv.stop()


async def _scrape(url: str):
    target = {
        "url": url,
        "name": "T",
        "selector_article": "article",
        "selector_title": "h2",
        "selector_link": "a",
        "max_articles": 5,
    }
    with patch.object(sources, "PLAYWRIGHT_TARGETS", [target]):
        return await sources.fetch_playwright_tier()


async def test_public_page_still_scrapes(hostile) -> None:
    articles = await _scrape(f"{PUBLIC}/plain")
    assert [a.url for a in articles] == ["https://news.example.com/a"]
    assert hostile.hits == ["/plain"]


async def test_page_cannot_reach_internal_addresses(hostile, caplog) -> None:
    with caplog.at_level(logging.WARNING, logger="scraper.url_guard"):
        articles = await _scrape(f"{PUBLIC}/page")

    assert [a.url for a in articles] == ["https://news.example.com/a"]
    # Public sub-resources still load, so the proxy is relaying, not failing closed by accident.
    assert "/public-img" in hostile.hits
    for path in ("/img", "/iframe", "/js"):
        assert path not in hostile.hits, f"{path} reached the internal server"
    assert hostile.ws_connects == 0, "WebSocket reached the internal port"
    assert hostile.udp_packets == 0, "WebRTC sent UDP to an internal address"
    for reason in ("reason=loopback", "reason=link-local", "reason=private"):
        assert reason in caplog.text


async def test_redirect_to_internal_address_is_blocked(hostile, caplog) -> None:
    with caplog.at_level(logging.WARNING, logger="scraper.url_guard"):
        articles = await _scrape(f"{PUBLIC}/redir")
    assert articles == []
    assert hostile.hits == ["/redir"]
    assert "reason=loopback" in caplog.text


async def test_meta_refresh_to_internal_address_is_blocked(hostile) -> None:
    await _scrape(f"{PUBLIC}/meta")
    await asyncio.sleep(0.5)
    assert "/landed" not in hostile.hits


@pytest.mark.parametrize("url", ["{internal}/plain", "file:///etc/passwd", "http://postgres:5432/"])
async def test_internal_target_is_refused_before_navigation(hostile, caplog, url: str) -> None:
    with caplog.at_level(logging.WARNING, logger="scraper.url_guard"):
        articles = await _scrape(url.format(internal=hostile.internal))
    assert articles == []
    assert hostile.hits == []
    assert "S7 blocked" in caplog.text


async def test_browser_is_launched_locked_down() -> None:
    """Proxy for all traffic, WebRTC UDP off, service workers blocked."""
    page = MagicMock(goto=AsyncMock(), query_selector_all=AsyncMock(return_value=[]))
    page.close = AsyncMock()
    context = MagicMock(new_page=AsyncMock(return_value=page))
    browser = MagicMock(new_context=AsyncMock(return_value=context), close=AsyncMock())
    pw = MagicMock()
    pw.chromium.launch = AsyncMock(return_value=browser)
    cm = MagicMock(__aenter__=AsyncMock(return_value=pw), __aexit__=AsyncMock(return_value=False))
    with patch("playwright.async_api.async_playwright", return_value=cm):
        await _scrape("https://news.example.com/")

    launch = pw.chromium.launch.await_args.kwargs
    assert launch["proxy"]["server"].startswith("http://127.0.0.1:")
    assert "--force-webrtc-ip-handling-policy=disable_non_proxied_udp" in launch["args"]
    assert browser.new_context.await_args.kwargs == {"service_workers": "block"}
    page.goto.assert_awaited_once()


class TestProxyDirect:
    """The proxy without a browser: one validated destination per connection."""

    async def _send(self, proxy_url: str, raw: bytes) -> bytes:
        host, port = proxy_url.removeprefix("http://").split(":")
        reader, writer = await asyncio.open_connection(host, int(port))
        writer.write(raw)
        await writer.drain()
        data = await asyncio.wait_for(reader.read(65536), 5)
        writer.close()
        return data

    async def test_connect_to_internal_address_is_refused(self, hostile) -> None:
        async with browser_proxy.BrowserProxy() as url:
            reply = await self._send(
                url, f"CONNECT 127.0.0.1:{hostile.port} HTTP/1.1\r\n\r\n".encode()
            )
        assert reply.startswith(b"HTTP/1.1 403")
        assert hostile.hits == []

    async def test_absolute_get_to_internal_address_is_refused(self, hostile) -> None:
        async with browser_proxy.BrowserProxy() as url:
            reply = await self._send(
                url, f"GET {hostile.internal}/plain HTTP/1.1\r\nHost: x\r\n\r\n".encode()
            )
        assert reply.startswith(b"HTTP/1.1 403")
        assert hostile.hits == []

    async def test_absolute_get_to_public_host_is_relayed(self, hostile) -> None:
        async with browser_proxy.BrowserProxy() as url:
            reply = await self._send(
                url, f"GET {PUBLIC}/plain HTTP/1.1\r\nHost: {PUBLIC_HOST}\r\n\r\n".encode()
            )
        assert reply.startswith(b"HTTP/1.0 200") or reply.startswith(b"HTTP/1.1 200")
        assert hostile.hits == ["/plain"]
        assert hostile.dialled == [(FAKE_PUBLIC_IP, 80)]  # connected to the checked address

    async def test_origin_form_request_is_refused(self, hostile) -> None:
        async with browser_proxy.BrowserProxy() as url:
            reply = await self._send(url, b"GET /plain HTTP/1.1\r\nHost: x\r\n\r\n")
        assert reply.startswith(b"HTTP/1.1 4")
        assert hostile.hits == []


async def _scrape_selector(url: str, selector_article: str):
    target = {
        "url": url,
        "name": "Zero Target",
        "selector_article": selector_article,
        "selector_title": "h2",
        "selector_link": "a",
        "max_articles": 5,
    }
    with patch.object(sources, "PLAYWRIGHT_TARGETS", [target]):
        return await sources.fetch_playwright_tier()


async def test_target_with_no_matches_warns_by_name(hostile, caplog) -> None:
    """N16 / Rule 12: a target that yields nothing must not be silent."""
    with caplog.at_level(logging.WARNING, logger="scraper.sources"):
        articles = await _scrape_selector(f"{PUBLIC}/plain", "article.no-such-class")
    assert articles == []
    assert "Zero Target" in caplog.text
    assert "0 articles" in caplog.text
    assert "matched 0 containers" in caplog.text


async def test_target_with_matches_does_not_warn(hostile, caplog) -> None:
    with caplog.at_level(logging.WARNING, logger="scraper.sources"):
        articles = await _scrape_selector(f"{PUBLIC}/plain", "article")
    assert len(articles) == 1
    assert "0 articles" not in caplog.text
