"""
Report finished notifications: the web app is told once per generation, a
failed report can be retried, and jobs killed by a restart do not hang forever.
"""

import hashlib
import hmac
import time
import uuid
from unittest.mock import AsyncMock, patch

import httpx

import report_repository as rpt_repo
from report import background, notify
from report.recovery import recover_interrupted_jobs
from tests.conftest import _DSN, TEST_SCHEMA, _TestPool, ensure_test_user, run_db

JOB_ID = "a8f2c812-daeb-43d1-ab05-dc75ab10a520"
USER = "notify-user"
HEADERS = {"X-Service-Key": "test", "X-User-Id": USER}


def _client(handler):
    real = httpx.AsyncClient
    return patch.object(
        notify.httpx,
        "AsyncClient",
        lambda **kw: real(transport=httpx.MockTransport(handler), **kw),
    )


def _secret(value: str):
    return patch.object(notify._settings, "internal_callback_secret", value)


def _configured():
    return patch.object(notify._settings, "web_internal_url", "http://web:3000")


async def test_posts_job_id_signed_with_the_callback_secret() -> None:
    seen = []

    def handler(request):
        seen.append(request)
        return httpx.Response(200, json={"result": "sent"})

    with _configured(), _secret("cb-secret"), _client(handler):
        await notify.notify_report_finished(JOB_ID)

    req = seen[0]
    assert str(req.url) == "http://web:3000/api/internal/report-notify"
    assert JOB_ID in req.content.decode()
    assert "X-Service-Key" not in req.headers  # the shared key is no longer used here
    ts = req.headers["X-Callback-Timestamp"]
    assert abs(int(ts) - time.time()) < 5
    expected = hmac.new(b"cb-secret", f"{ts}.".encode() + req.content, hashlib.sha256).hexdigest()
    assert req.headers["X-Callback-Signature"] == expected


async def test_each_attempt_is_signed_afresh() -> None:
    seen = []

    def handler(request):
        seen.append(request)
        return httpx.Response(502)

    with (
        _configured(),
        _secret("cb-secret"),
        _client(handler),
        patch.object(notify.asyncio, "sleep", AsyncMock()),
    ):
        await notify.notify_report_finished(JOB_ID)
    # signature must match its own timestamp on every retry
    for req in seen:
        ts = req.headers["X-Callback-Timestamp"]
        good = hmac.new(b"cb-secret", f"{ts}.".encode() + req.content, hashlib.sha256).hexdigest()
        assert req.headers["X-Callback-Signature"] == good


async def test_does_nothing_when_the_callback_secret_is_unset() -> None:
    calls = []
    with _configured(), _secret(""), _client(lambda r: calls.append(1)):
        await notify.notify_report_finished(JOB_ID)
    assert calls == []


async def test_retries_then_gives_up_without_raising() -> None:
    calls = []

    def handler(request):
        calls.append(1)
        return httpx.Response(502)

    with (
        _configured(),
        _secret("cb-secret"),
        _client(handler),
        patch.object(notify.asyncio, "sleep", AsyncMock()),
    ):
        await notify.notify_report_finished(JOB_ID)

    assert len(calls) == len(notify.RETRY_DELAYS_SECONDS) + 1


async def test_does_nothing_when_the_web_url_is_unset() -> None:
    calls = []
    with (
        patch.object(notify._settings, "web_internal_url", ""),
        _client(lambda r: calls.append(1)),
    ):
        await notify.notify_report_finished(JOB_ID)
    assert calls == []


async def _run_background(*, generation_error: bool, versioned: bool = False) -> AsyncMock:
    notified = AsyncMock()
    repo = AsyncMock()
    generate = AsyncMock(side_effect=RuntimeError("boom") if generation_error else None)
    generate.return_value = type(
        "Report",
        (),
        {
            "urgency_score": 1,
            "peer_benchmark_percentile": 1.0,
            "compliance_gap_count": None,
            "session_id": "sess",
            "model_dump": lambda self, **kw: {},
        },
    )()
    with (
        patch.object(background, "acquire_for_tenant") as acquire,
        patch.object(background, "rpt_repo", repo),
        patch.object(background, "repo", AsyncMock()),
        patch.object(background, "generate_report_data", generate),
        patch.object(background, "render_pdf_safe", AsyncMock(return_value=None)),
        patch.object(background, "build_gemini", lambda: None),
        patch.object(background, "_enc_key", b"k" * 32),
        patch.object(background, "notify_report_finished", notified),
    ):
        acquire.return_value.__aenter__ = AsyncMock()
        acquire.return_value.__aexit__ = AsyncMock(return_value=False)
        await background.generate_report_background(
            None, JOB_ID, "sess", {}, [], versioned=versioned
        )
    return notified


async def test_notifies_when_generation_completes() -> None:
    (await _run_background(generation_error=False)).assert_awaited_once_with(JOB_ID)


async def test_notifies_when_generation_fails() -> None:
    (await _run_background(generation_error=True)).assert_awaited_once_with(JOB_ID)


async def test_admin_regeneration_does_not_email_the_user() -> None:
    (await _run_background(generation_error=False, versioned=True)).assert_not_awaited()


def _session_with_job(db_conn, status: str) -> tuple[str, str]:
    session_id = str(uuid.uuid4())
    ensure_test_user(db_conn, USER)
    run_db(
        db_conn.execute(
            "INSERT INTO audit_sessions (id, user_id, track, status) "
            "VALUES ($1, $2, 'hni', 'completed')",
            session_id,
            USER,
        )
    )
    job_id = run_db(rpt_repo.create_job(db_conn, session_id))
    run_db(rpt_repo.update_job_status(db_conn, job_id, status))
    run_db(db_conn.execute("UPDATE report_jobs SET notified_at = NOW() WHERE id = $1", job_id))
    return session_id, job_id


def _generate(client, session_id: str):
    body = {"session_id": session_id}
    return client.post("/report/generate", json=body, headers=HEADERS)


def test_generate_retries_a_failed_job(test_client, db_conn) -> None:
    session_id, job_id = _session_with_job(db_conn, "failed")
    with patch("routers.report.generate_report_background", AsyncMock()) as task:
        resp = test_client.post(
            "/report/generate", json={"session_id": session_id}, headers=HEADERS
        )
    assert resp.json() == {"report_id": job_id, "status": "pending"}
    task.assert_awaited_once()
    job = run_db(rpt_repo.get_job(db_conn, job_id))
    assert job["notified_at"] is None  # the retry may notify again


def test_generate_does_not_rerun_a_completed_job(test_client, db_conn) -> None:
    session_id, job_id = _session_with_job(db_conn, "completed")
    with patch("routers.report.generate_report_background", AsyncMock()) as task:
        resp = test_client.post(
            "/report/generate", json={"session_id": session_id}, headers=HEADERS
        )
    assert resp.json()["status"] == "completed"
    task.assert_not_awaited()


def test_recovery_fails_interrupted_jobs_and_keeps_finished_ones(db_conn) -> None:
    _, stuck = _session_with_job(db_conn, "processing")
    stored_session, stored = _session_with_job(db_conn, "processing")
    run_db(
        rpt_repo.store_artifact(
            db_conn,
            stored_session,
            pdf_encrypted=None,
            urgency_score=1,
            peer_benchmark_percentile=1.0,
            findings_json={},
        )
    )
    _, done = _session_with_job(db_conn, "completed")

    recovered = run_db(recover_interrupted_jobs(_TestPool(_DSN, TEST_SCHEMA)))

    assert sorted(recovered) == sorted([stuck, stored])
    statuses = {j: run_db(rpt_repo.get_job(db_conn, j))["status"] for j in (stuck, stored, done)}
    assert statuses == {stuck: "failed", stored: "completed", done: "completed"}
