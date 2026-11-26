"""Per-finding Gemini calls run concurrently, bounded, and keep finding order."""

import asyncio
from unittest.mock import MagicMock

from config import TRACK_ENTERPRISE
from gemini_client import GeminiClient
from report.compliance import generate_compliance_appendix
from report.constants import GEMINI_REPORT_CONCURRENCY
from report.narrative import enhance_findings_with_ai


class _Tracker:
    """Fake generate() recording peak concurrency; later calls finish first."""

    def __init__(self, total: int) -> None:
        self.total = total
        self.calls = 0
        self.in_flight = 0
        self.peak = 0

    async def generate(self, prompt: str, *args, **kwargs) -> str:
        index = self.calls
        self.calls += 1
        self.in_flight += 1
        self.peak = max(self.peak, self.in_flight)
        await asyncio.sleep(0.002 * (self.total - index))
        self.in_flight -= 1
        marker = next(word for word in prompt.split() if word.startswith("marker-"))
        return f"rec for {marker}"


def _findings(count: int) -> list[dict]:
    return [
        {
            "domain": "CPP-01",
            "domain_name": "Physical Security",
            "question": f"marker-{i} ?",
            "answer": "No",
            "severity": "high",
        }
        for i in range(count)
    ]


def _gemini(tracker: _Tracker) -> MagicMock:
    mock = MagicMock(spec=GeminiClient)
    mock.generate = tracker.generate
    return mock


async def test_recommendations_run_concurrently_up_to_the_limit_in_order() -> None:
    count = GEMINI_REPORT_CONCURRENCY * 3
    tracker = _Tracker(count)
    result = await enhance_findings_with_ai(_findings(count), "hni", gemini=_gemini(tracker))
    assert tracker.peak == GEMINI_REPORT_CONCURRENCY
    assert [f["recommendation"] for f in result] == [f"rec for marker-{i}" for i in range(count)]


async def test_compliance_mappings_run_concurrently_up_to_the_limit() -> None:
    count = GEMINI_REPORT_CONCURRENCY * 2
    tracker = _Tracker(count)
    mappings = await generate_compliance_appendix(
        _findings(count), TRACK_ENTERPRISE, gemini=_gemini(tracker)
    )
    assert tracker.peak == GEMINI_REPORT_CONCURRENCY
    assert len(mappings) == count
