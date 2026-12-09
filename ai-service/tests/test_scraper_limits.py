"""S25: a hostile or broken scraper target cannot exhaust bandwidth or stall a run.

RSS limits live in test_safe_http.py. Here: the browser proxy's per-target byte
budget (driven by a plain asyncio client, no Chromium) and the Playwright tier's
per-target time budget and budget reset (real Chromium, like test_browser_proxy.py).
"""

import asyncio
import time
from unittest.mock import patch

import pytest

from scraper import browser_proxy, sources, url_guard
from scraper.browser_proxy import BrowserProxy, ByteBudget
from tests.ssrf_fixtures import (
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
BIG = 3 * 1024 * 1024


@pytest.fixture
def server(monkeypatch):
    srv = HostileServer()
    srv.routes.update(
        {
            "/plain": lambda s: (200, {}, ARTICLE),
            "/big": lambda s: (200, {"Content-Type": "application/octet-stream"}, b"x" * BIG),
            "/big.js": lambda s: (200, {"Content-Type": "text/javascript"}, "x" * BIG),
            "/page-with-big-script": lambda s: (
                200,
                {},
                f"{ARTICLE}<script src='/big.js'></script>",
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


async def _get_via_proxy(proxy_url: str, path: str) -> tuple[bytes, bytes]:
    """(status line, body bytes received) for a GET through the proxy."""
    port = int(proxy_url.rsplit(":", 1)[1])
    reader, writer = await asyncio.open_connection("127.0.0.1", port)
    writer.write(f"GET {PUBLIC}{path} HTTP/1.1\r\nHost: {PUBLIC_HOST}\r\n\r\n".encode())
    await writer.drain()
    data = b""
    try:
        while chunk := await asyncio.wait_for(reader.read(65536), 10):
            data += chunk
    except (ConnectionError, TimeoutError):
        pass
    writer.close()
    head, _, body = data.partition(b"\r\n\r\n")
    return head.split(b"\r\n")[0], body


class TestByteBudget:
    def test_charges_up_to_the_limit_then_refuses(self) -> None:
        budget = ByteBudget(100)
        assert budget.charge(60) is True
        assert budget.charge(40) is True  # exactly at the limit is allowed
        assert budget.exceeded is False
        assert budget.charge(1) is False
        assert budget.exceeded is True
        assert budget.charge(1) is False  # stays refused

    def test_refused_bytes_are_not_counted(self) -> None:
        budget = ByteBudget(100)
        assert budget.charge(150) is False
        assert budget.used == 0

    def test_reset_starts_a_new_budget(self) -> None:
        budget = ByteBudget(10)
        budget.charge(11)
        budget.reset()
        assert budget.exceeded is False
        assert budget.charge(10) is True


async def test_proxy_stops_relaying_at_the_byte_budget(server, caplog) -> None:
    limit = 200_000
    async with BrowserProxy(max_bytes=limit) as proxy_url:
        _, body = await _get_via_proxy(proxy_url, "/big")
    assert 0 < len(body) <= limit
    assert len(body) < BIG


async def test_proxy_refuses_new_connections_once_exceeded(server) -> None:
    async with BrowserProxy(max_bytes=200_000) as proxy_url:
        await _get_via_proxy(proxy_url, "/big")
        hits_before = len(server.hits)
        status, _ = await _get_via_proxy(proxy_url, "/plain")
    assert b"503" in status
    assert len(server.hits) == hits_before, "an over-budget request still reached the server"


async def test_new_target_resets_the_budget(server) -> None:
    proxy = BrowserProxy(max_bytes=200_000)
    async with proxy as proxy_url:
        await _get_via_proxy(proxy_url, "/big")
        proxy.new_target()
        status, body = await _get_via_proxy(proxy_url, "/plain")
    assert b"200" in status
    assert b"Warehouse burglary" in body


def _target(path: str, name: str) -> dict:
    return {
        "url": f"{PUBLIC}{path}",
        "name": name,
        "selector_article": "article",
        "selector_title": "h2",
        "selector_link": "a",
        "max_articles": 5,
    }


async def test_slow_target_is_cut_off_by_the_time_budget(server, monkeypatch) -> None:
    def slow(srv):
        time.sleep(3)
        return 200, {}, ARTICLE

    server.routes["/slow"] = slow
    monkeypatch.setattr(sources, "TARGET_BUDGET_SECONDS", 1)
    started = time.monotonic()
    with patch.object(sources, "PLAYWRIGHT_TARGETS", [_target("/slow", "Slow")]):
        articles = await sources.fetch_playwright_tier()
    assert articles == []
    assert time.monotonic() - started < 2.8


async def test_next_target_gets_a_fresh_byte_budget(server, monkeypatch) -> None:
    """Target 1 loads a huge script and uses up its budget; target 2 must still be scraped."""
    monkeypatch.setattr(browser_proxy, "MAX_TARGET_BYTES", 200_000)
    targets = [_target("/page-with-big-script", "First"), _target("/plain", "Second")]
    with patch.object(sources, "PLAYWRIGHT_TARGETS", targets):
        articles = await sources.fetch_playwright_tier()
    assert "Second" in {a.source_name for a in articles}
