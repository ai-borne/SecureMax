"""Gemini sometimes wraps JSON in a code fence; the compliance table must still use it."""

import json
from unittest.mock import AsyncMock

import pytest

from report.compliance import _fallback_mapping, _map_single_finding

REPLY = {
    "iso_clause": "A.11.1.2 Physical entry controls",
    "psara_section": "Section 15",
    "remediation_owner_role": "Facility Security Manager",
}


def _gemini(reply: str) -> AsyncMock:
    return AsyncMock(generate=AsyncMock(return_value=reply))


@pytest.mark.parametrize(
    "template", ["{}", "```json\n{}\n```", "```\n{}\n```", "  ```json\n{}\n```  \n"]
)
async def test_model_answer_is_used_with_or_without_a_code_fence(template):
    reply = template.replace("{}", json.dumps(REPLY, indent=2))
    mapping = await _map_single_finding({"domain": "CPP-01"}, _gemini(reply))

    assert mapping.iso_clause == REPLY["iso_clause"]
    assert mapping.remediation_owner_role == REPLY["remediation_owner_role"]


async def test_unreadable_reply_still_falls_back():
    mapping = await _map_single_finding({"domain": "CPP-01"}, _gemini("```json\nnot json\n```"))
    assert mapping == _fallback_mapping("CPP-01")
