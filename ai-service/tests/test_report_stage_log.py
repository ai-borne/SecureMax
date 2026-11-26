"""Report stages are logged with timings, without answers or full session ids."""

import logging

import pytest

from report.generator import generate_report_data
from report.stage_log import log_stage

SESSION_ID = "d7ea64c5-54c2-45bc-bd58-ea5283db3404"


def _messages(caplog: pytest.LogCaptureFixture) -> list[str]:
    return [r.getMessage() for r in caplog.records if r.name.startswith("report")]


def test_logs_start_before_the_work_and_duration_after(caplog) -> None:
    caplog.set_level(logging.INFO, logger="report")
    with log_stage("render_pdf", SESSION_ID):
        assert _messages(caplog) == ["report d7ea64c5 stage=render_pdf started"]
    assert _messages(caplog)[-1].startswith("report d7ea64c5 stage=render_pdf done in ")


def test_logs_a_failed_stage_and_reraises(caplog) -> None:
    caplog.set_level(logging.INFO, logger="report")
    with pytest.raises(ValueError), log_stage("store", SESSION_ID):
        raise ValueError("secret detail")
    assert "stage=store failed after " in _messages(caplog)[-1]
    assert "secret detail" not in " ".join(_messages(caplog))


def test_info_records_have_a_handler_without_enabling_root_info() -> None:
    report_logger = logging.getLogger("report")
    assert report_logger.isEnabledFor(logging.INFO)
    assert report_logger.handlers
    assert logging.getLogger().level != logging.INFO


async def test_generator_logs_its_stages_without_answer_text(caplog) -> None:
    caplog.set_level(logging.INFO, logger="report")
    events = [
        {
            "question_node_id": "q1",
            "domain": "CPP-01",
            "question_text": "Is the gate manned?",
            "answer": "PRIVATE-ANSWER",
            "score_drop_trigger": True,
        }
    ]
    await generate_report_data({"events": events, "track": "hni", "session_id": SESSION_ID})
    text = " ".join(_messages(caplog))
    assert "stage=findings done" in text
    assert "PRIVATE-ANSWER" not in text
    assert SESSION_ID not in text
