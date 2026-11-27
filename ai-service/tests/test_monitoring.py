"""
Sentry must never receive audit content (Rule 14: no PII leaves the server).
Intent: an answer held in a local variable, a request body, a log line and an
exception message, plus a user email, all stay out of everything Sentry would
send — while the error itself (type and stack) still gets through.
"""

import logging
from collections.abc import Iterator
from unittest.mock import patch

import pytest
import sentry_sdk
from fastapi import FastAPI, Request
from fastapi.testclient import TestClient
from sentry_sdk.transport import Transport

from config import Settings
from monitoring import init_sentry

SECRET_ANSWER = "No CCTV covers the rear gate after 10pm"
EMAIL = "owner@example.com"
FAKE_DSN = "https://public@o0.ingest.example.invalid/1"


class _Capture(Transport):
    def __init__(self, options=None) -> None:
        super().__init__(options)
        self.payloads: list[bytes] = []

    def capture_envelope(self, envelope) -> None:
        self.payloads.append(envelope.serialize())


@pytest.fixture
def sent() -> Iterator[_Capture]:
    transport = _Capture()
    init_sentry(Settings(sentry_dsn=FAKE_DSN), transport=transport)
    yield transport
    sentry_sdk.get_client().close()
    sentry_sdk.init()  # back to a disabled client


def _everything_sent(transport: _Capture) -> str:
    sentry_sdk.flush()
    return b"".join(transport.payloads).decode("utf-8", errors="replace")


def _fail_with_audit_data() -> None:
    answer = SECRET_ANSWER  # noqa: F841 — would appear in frame locals if captured
    logging.getLogger("report").warning("decrypted answer: %s", SECRET_ANSWER)
    raise ValueError(f"cannot score answer for {EMAIL}")


def test_audit_content_never_reaches_sentry(sent: _Capture) -> None:
    sentry_sdk.set_user({"email": EMAIL})
    try:
        _fail_with_audit_data()
    except ValueError:
        sentry_sdk.capture_exception()

    payload = _everything_sent(sent)
    assert "ValueError" in payload  # the error itself is reported
    assert "_fail_with_audit_data" in payload  # with its stack
    assert SECRET_ANSWER not in payload
    assert EMAIL not in payload


def test_request_bodies_and_headers_never_reach_sentry(sent: _Capture) -> None:
    app = FastAPI()

    @app.post("/answer")
    async def answer(request: Request) -> None:
        await request.json()
        raise RuntimeError("boom")

    TestClient(app, raise_server_exceptions=False).post(
        "/answer",
        json={"answer": SECRET_ANSWER},
        headers={"X-Service-Key": "svc-secret-key", "X-User-Id": "user-123"},
    )

    payload = _everything_sent(sent)
    assert "RuntimeError" in payload
    assert SECRET_ANSWER not in payload
    assert "svc-secret-key" not in payload
    assert "user-123" not in payload


def test_sentry_is_off_without_a_dsn() -> None:
    with patch.object(sentry_sdk, "init") as init:
        init_sentry(Settings(sentry_dsn=""))
    init.assert_not_called()
