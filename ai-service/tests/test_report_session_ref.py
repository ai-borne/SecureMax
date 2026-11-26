"""
Payment, coupon and dashboard links address a report by its audit session id.
The report endpoints must accept that as well as the job id — for the owner only.
"""

import uuid

import pytest

import report_repository as rpt_repo
from report.constants import REPORT_JOB_COMPLETED
from tests.conftest import ensure_test_user, run_db

OWNER = "ref-owner"
ENDPOINTS = ["status", "summary", "full", "checklist"]


def _paid_report(db_conn) -> tuple[str, str]:
    session_id = str(uuid.uuid4())
    ensure_test_user(db_conn, OWNER)
    run_db(
        db_conn.execute(
            "INSERT INTO audit_sessions (id, user_id, track, status, paid) "
            "VALUES ($1, $2, 'hni', 'completed', TRUE)",
            session_id,
            OWNER,
        )
    )
    job_id = run_db(rpt_repo.create_job(db_conn, session_id))
    run_db(rpt_repo.update_job_status(db_conn, job_id, REPORT_JOB_COMPLETED))
    run_db(
        rpt_repo.store_artifact(
            db_conn,
            session_id,
            pdf_encrypted=None,
            urgency_score=1,
            peer_benchmark_percentile=1.0,
            findings_json={},
        )
    )
    return session_id, job_id


def _get(client, ref: str, endpoint: str, user: str = OWNER):
    headers = {"X-Service-Key": "test", "X-User-Id": user}
    return client.get(f"/report/{ref}/{endpoint}", headers=headers)


def test_status_by_session_id_reports_the_job(test_client, db_conn) -> None:
    session_id, job_id = _paid_report(db_conn)
    data = _get(test_client, session_id, "status").json()
    assert data["report_id"] == job_id
    assert data["session_id"] == session_id
    assert data["downloadable"] is True


@pytest.mark.parametrize("endpoint", ENDPOINTS)
def test_session_id_behaves_like_the_job_id(test_client, db_conn, endpoint) -> None:
    session_id, job_id = _paid_report(db_conn)
    by_session = _get(test_client, session_id, endpoint)
    by_job = _get(test_client, job_id, endpoint)
    assert by_session.status_code == by_job.status_code
    assert by_session.json() == by_job.json()


@pytest.mark.parametrize("endpoint", ENDPOINTS)
def test_another_user_cannot_use_the_session_id(test_client, db_conn, endpoint) -> None:
    session_id, _ = _paid_report(db_conn)
    ensure_test_user(db_conn, "intruder")
    assert _get(test_client, session_id, endpoint, user="intruder").status_code == 403


def test_unknown_id_is_still_not_found(test_client, db_conn) -> None:
    assert _get(test_client, str(uuid.uuid4()), "status").status_code == 404
