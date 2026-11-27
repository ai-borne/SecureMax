"""
Job heartbeats: the uptime service alerts when a ping is late or reports failure.
Intent: success pings the URL, failure pings URL/fail, no URL means no request,
and a broken heartbeat service never breaks (or leaks the URL from) the job.
"""

import logging
from unittest.mock import patch

import httpx
import pytest

import heartbeat

URL = "https://uptime.example.invalid/api/v1/heartbeat/secret-token"


def _client(handler):
    real = httpx.AsyncClient
    return patch.object(
        heartbeat.httpx,
        "AsyncClient",
        lambda **kw: real(transport=httpx.MockTransport(handler), **kw),
    )


async def _pinged(**kwargs) -> list[str]:
    seen: list[str] = []

    def handler(request: httpx.Request) -> httpx.Response:
        seen.append(str(request.url))
        return httpx.Response(200)

    with _client(handler):
        await heartbeat.ping(**kwargs)
    return seen


async def test_success_pings_the_url() -> None:
    assert await _pinged(url=URL) == [URL]


async def test_failure_pings_the_fail_url() -> None:
    assert await _pinged(url=URL, failed=True) == [f"{URL}/fail"]


async def test_no_url_sends_nothing() -> None:
    assert await _pinged(url="") == []


async def test_unreachable_service_is_logged_without_the_secret_url(
    caplog: pytest.LogCaptureFixture,
) -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        raise httpx.ConnectError("down", request=request)

    with _client(handler), caplog.at_level(logging.WARNING):
        await heartbeat.ping(URL, job="daily_scraper")  # must not raise
    assert "daily_scraper" in caplog.text
    assert "secret-token" not in caplog.text
