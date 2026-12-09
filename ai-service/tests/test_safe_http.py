"""S7: the RSS tier refuses internal destinations, on every redirect, at connect time."""

import gzip
import logging
import time

import pytest

from scraper import safe_http, url_guard
from scraper.safe_http import ResponseTooLargeError
from scraper.sources import fetch_rss_feed
from scraper.url_guard import BlockedURLError
from tests.ssrf_fixtures import (
    FAKE_PUBLIC_IP,
    PRIVATE_IP,
    PRIVATE_NAME,
    PUBLIC_HOST,
    HostileServer,
    fake_resolver,
    remap_public,
)

FEED = f"http://{PUBLIC_HOST}/feed"


def _rss(link: str) -> str:
    return (
        "<rss><channel><item><title>Warehouse burglary</title>"
        f"<link>{link}</link>"
        "<description>burglary theft CCTV break-in at a warehouse</description>"
        "</item></channel></rss>"
    )


def _redirect(location: str):
    return lambda srv: (302, {"Location": location.format(srv=srv)}, "")


@pytest.fixture
def hostile(monkeypatch):
    srv = HostileServer()
    srv.routes["/feed"] = lambda s: (
        200,
        {"Content-Type": "application/rss+xml"},
        _rss("https://news.example.com/a"),
    )
    srv.routes["/internal"] = lambda s: (200, {}, _rss("https://news.example.com/secret"))
    srv.start()
    srv.dialled = []
    target = remap_public(srv, srv.dialled)
    monkeypatch.setattr(
        url_guard, "_getaddrinfo", fake_resolver({PUBLIC_HOST}, {PRIVATE_NAME: PRIVATE_IP})
    )
    original = safe_http.AutoBackend.connect_tcp

    async def connect(self, host, port, *args, **kwargs):
        host, port = target(host, port)
        return await original(self, host, port, *args, **kwargs)

    monkeypatch.setattr(safe_http.AutoBackend, "connect_tcp", connect)
    yield srv
    srv.stop()


async def test_public_feed_is_fetched(hostile) -> None:
    articles = await fetch_rss_feed(FEED, "Test")
    assert [a.url for a in articles] == ["https://news.example.com/a"]
    assert hostile.dialled == [(FAKE_PUBLIC_IP, 80)]


async def test_redirect_to_public_path_is_followed(hostile) -> None:
    hostile.routes["/old"] = _redirect("/feed")
    articles = await fetch_rss_feed(f"http://{PUBLIC_HOST}/old", "Test")
    assert len(articles) == 1
    assert hostile.hits == ["/old", "/feed"]


@pytest.mark.parametrize(
    ("location", "reason"),
    [
        ("{srv.internal}/internal", "loopback"),
        ("http://127.0.0.1/internal", "loopback"),
        ("http://169.254.169.254/latest/meta-data/", "link-local"),
        ("http://[::ffff:127.0.0.1]/internal", "ipv4-mapped:loopback"),
        ("http://2130706433/internal", "non-canonical-ip"),
        ("http://postgres:5432/", "single-label"),
        (f"http://{PRIVATE_NAME}/internal", "private"),
        ("file:///etc/passwd", "scheme"),
    ],
)
async def test_redirect_to_internal_address_is_blocked_and_logged(
    hostile, caplog, location: str, reason: str
) -> None:
    hostile.routes["/redir"] = _redirect(location)
    with (
        caplog.at_level(logging.WARNING, logger="scraper.url_guard"),
        pytest.raises(BlockedURLError) as exc,
    ):
        await fetch_rss_feed(f"http://{PUBLIC_HOST}/redir", "Test")
    assert exc.value.reason == reason
    assert hostile.hits == ["/redir"]  # the internal target was never reached
    assert f"reason={reason}" in caplog.text


async def test_feed_url_itself_is_checked(hostile) -> None:
    with pytest.raises(BlockedURLError):
        await fetch_rss_feed(f"{hostile.internal}/internal", "Test")
    assert hostile.hits == []


async def test_connection_goes_to_the_checked_address(hostile, monkeypatch) -> None:
    """DNS rebinding: a second lookup would say 127.0.0.1; the client must not do one."""
    answers = [[FAKE_PUBLIC_IP], ["127.0.0.1"], ["127.0.0.1"]]
    lookups: list[str] = []

    async def rebinding(host: str, port: int) -> list[str]:
        lookups.append(host)
        return answers[len(lookups) - 1]

    monkeypatch.setattr(url_guard, "_getaddrinfo", rebinding)
    articles = await fetch_rss_feed(FEED, "Test")
    assert len(articles) == 1
    assert lookups == [PUBLIC_HOST]
    assert hostile.dialled == [(FAKE_PUBLIC_IP, 80)]


async def test_redirect_loop_stops(hostile) -> None:
    hostile.routes["/loop"] = _redirect("/loop")
    with pytest.raises(ConnectionError, match="redirects"):
        await fetch_rss_feed(f"http://{PUBLIC_HOST}/loop", "Test")
    assert len(hostile.hits) == safe_http.MAX_REDIRECTS + 1


# --- S25: a hostile or broken feed cannot exhaust memory or stall a run -------------------


def _feed_route(body: str | bytes, headers: dict[str, str] | None = None):
    return lambda srv: (200, {"Content-Type": "application/rss+xml", **(headers or {})}, body)


async def test_oversized_feed_is_refused(hostile, monkeypatch) -> None:
    monkeypatch.setattr(safe_http, "MAX_BODY_BYTES", 1000)
    hostile.routes["/feed"] = _feed_route(_rss("https://news.example.com/a") + " " * 5000)
    with pytest.raises(ResponseTooLargeError):
        await fetch_rss_feed(FEED, "Test")


async def test_compressed_bomb_is_capped_after_decoding(hostile, monkeypatch) -> None:
    """Small on the wire (so Content-Length looks fine), huge once decompressed."""
    monkeypatch.setattr(safe_http, "MAX_BODY_BYTES", 1000)
    bomb = gzip.compress((_rss("https://news.example.com/a") + " " * 50_000).encode())
    assert len(bomb) < 1000
    hostile.routes["/feed"] = _feed_route(bomb, {"Content-Encoding": "gzip"})
    with pytest.raises(ResponseTooLargeError):
        await fetch_rss_feed(FEED, "Test")


async def test_feed_exactly_at_the_cap_still_parses(hostile, monkeypatch) -> None:
    body = _rss("https://news.example.com/a")
    monkeypatch.setattr(safe_http, "MAX_BODY_BYTES", len(body.encode()))
    hostile.routes["/feed"] = _feed_route(body)
    articles = await fetch_rss_feed(FEED, "Test")
    assert [a.url for a in articles] == ["https://news.example.com/a"]


async def test_compressed_feed_under_the_cap_still_parses(hostile) -> None:
    body = gzip.compress(_rss("https://news.example.com/a").encode())
    hostile.routes["/feed"] = _feed_route(body, {"Content-Encoding": "gzip"})
    articles = await fetch_rss_feed(FEED, "Test")
    assert [a.url for a in articles] == ["https://news.example.com/a"]


async def test_slow_feed_hits_the_overall_deadline(hostile, monkeypatch) -> None:
    monkeypatch.setattr(safe_http, "FETCH_BUDGET_SECONDS", 0.5)

    def slow(srv):
        time.sleep(3)
        return 200, {}, _rss("https://news.example.com/a")

    hostile.routes["/feed"] = slow
    started = time.monotonic()
    with pytest.raises(TimeoutError):
        await fetch_rss_feed(FEED, "Test")
    assert time.monotonic() - started < 2.0
