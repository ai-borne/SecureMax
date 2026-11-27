"""
A report whose PDF failed to render must be marked failed, not ready.
Otherwise the owner is emailed "your report is ready" and the download 404s.
"""

from unittest.mock import AsyncMock, patch

from report import background
from report.constants import REPORT_JOB_COMPLETED, REPORT_JOB_FAILED

JOB_ID = "b1c2d3e4-0000-4000-8000-000000000001"


class _Report:
    urgency_score = 1
    peer_benchmark_percentile = 1.0
    compliance_gap_count = None
    session_id = "sess"

    def model_dump(self, **kw):
        return {}


async def _run(pdf: bytes | None) -> tuple[AsyncMock, AsyncMock]:
    rpt_repo, session_repo = AsyncMock(), AsyncMock()
    with (
        patch.object(background, "acquire_for_tenant") as acquire,
        patch.object(background, "rpt_repo", rpt_repo),
        patch.object(background, "repo", session_repo),
        patch.object(background, "generate_report_data", AsyncMock(return_value=_Report())),
        patch.object(background, "render_pdf_safe", AsyncMock(return_value=pdf)),
        patch.object(background, "build_gemini", lambda: None),
        patch.object(background, "_enc_key", b"k" * 32),
        patch.object(background, "notify_report_finished", AsyncMock()),
    ):
        acquire.return_value.__aenter__ = AsyncMock()
        acquire.return_value.__aexit__ = AsyncMock(return_value=False)
        await background.generate_report_background(None, JOB_ID, "sess", {}, [])
    return rpt_repo, session_repo


def _final_status(rpt_repo: AsyncMock) -> str:
    return rpt_repo.update_job_status.await_args_list[-1].args[2]


async def test_missing_pdf_marks_the_job_failed_and_not_ready() -> None:
    rpt_repo, session_repo = await _run(None)
    assert _final_status(rpt_repo) == REPORT_JOB_FAILED
    rpt_repo.store_artifact.assert_not_awaited()
    session_repo.mark_report_ready.assert_not_awaited()


async def test_rendered_pdf_marks_the_job_completed_and_ready() -> None:
    rpt_repo, session_repo = await _run(b"%PDF-1.7 test")
    assert _final_status(rpt_repo) == REPORT_JOB_COMPLETED
    rpt_repo.store_artifact.assert_awaited_once()
    session_repo.mark_report_ready.assert_awaited_once()
