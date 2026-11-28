"""scripts/dev_run_audit.py: fills in an audit through the real API for local testing."""

import pytest

from questionnaire import get_entry_node_id, get_node_map
from scripts import dev_run_audit as script


class _Api:
    """Behaves like the questionnaire API, routing with the real graph."""

    def __init__(self, track: str, health: dict) -> None:
        from questionnaire import determine_next_node

        self._route = determine_next_node
        self.nodes = get_node_map(track)
        self.current = get_entry_node_id(track)
        self.health = health
        self.calls: list[str] = []
        self.answers: dict[str, object] = {}

    def get(self, path: str) -> dict:
        self.calls.append(path)
        if path == "/health":
            return self.health
        return {"status": "completed"}

    def post(self, path: str, body: dict) -> dict:
        self.calls.append(path)
        if path == "/questionnaire/start":
            return {"session_id": "s1", "first_question": self._question()}
        if path == "/report/generate":
            return {"report_id": "job1", "status": "pending"}
        node = self.nodes[self.current]
        assert body["question_id"] == self.current
        for value in body["answer"] if isinstance(body["answer"], list) else [body["answer"]]:
            assert not node.get("options") or value in node["options"]
        self.answers[self.current] = body["answer"]
        self.current = self._route(node, body["answer"], self.nodes)
        done = not self.current or self.nodes[self.current].get("is_terminal", False)
        return {"next_question": None if done else self._question(), "is_complete": done}

    def _question(self) -> dict:
        node = self.nodes[self.current]
        return {
            "id": node["id"],
            "question_type": node["question_type"],
            "options": node.get("options"),
        }


FAKE = {"status": "healthy", "ai_mode": "fake"}
LIVE = {"status": "healthy"}


@pytest.mark.parametrize(
    ("track", "profile"),
    [("hni", "high-risk"), ("hni", "low-risk"), ("enterprise", "high-risk")],
)
def test_completes_the_audit_and_generates_the_report(track, profile):
    api = _Api(track, FAKE)
    result = script.run(api, track=track, profile=profile, user_id="u1", pause=0)

    assert result.completed
    assert result.report_id == "job1"
    assert result.answered == len(api.answers) > 20
    assert "/report/job1/status" in api.calls


def test_uses_the_profile_answer_and_reports_the_ones_it_had_to_fill_in():
    api = _Api("hni", FAKE)
    result = script.run(api, track="hni", profile="low-risk", user_id="u1", pause=0)
    scripted = script.load_answers("hni", "low-risk")

    assert api.answers["hni_q1_property_type"] == scripted["hni_q1_property_type"]
    assert result.filled_in
    assert set(result.filled_in).isdisjoint(
        q for q, a in scripted.items() if api.answers.get(q) == a
    )


def test_stop_before_leaves_the_last_questions_for_the_browser():
    full = script.run(_Api("hni", FAKE), track="hni", profile="high-risk", user_id="u1", pause=0)
    api = _Api("hni", FAKE)
    result = script.run(api, track="hni", profile="high-risk", user_id="u1", stop_before=3, pause=0)

    assert result.answered == full.answered - 3
    assert not result.completed
    assert "/report/generate" not in api.calls


def test_refuses_to_spend_real_credits_unless_asked():
    api = _Api("hni", LIVE)
    with pytest.raises(script.ScriptError, match="--allow-real-ai"):
        script.run(api, track="hni", profile="high-risk", user_id="u1", pause=0)
    assert api.calls == ["/health"]

    result = script.run(
        _Api("hni", LIVE),
        track="hni",
        profile="high-risk",
        user_id="u1",
        allow_real_ai=True,
        pause=0,
    )
    assert result.completed


@pytest.mark.parametrize(
    "url", ["https://raivanglobal.com", "http://189.72.181.45:8000", "http://localhost.evil.com"]
)
def test_only_talks_to_this_machine(url):
    with pytest.raises(script.ScriptError, match="local"):
        script.Api(url, service_key="k", user_id="u1")


def test_unknown_profile_is_reported():
    with pytest.raises(script.ScriptError, match="enterprise-low-risk"):
        script.load_answers("enterprise", "low-risk")


class _BusyApi(_Api):
    """Has an unfinished audit until it is abandoned."""

    busy = True

    def post(self, path: str, body: dict | None = None) -> dict:
        if path == "/questionnaire/old/abandon":
            self.busy = False
            return {"status": "abandoned"}
        if path == "/questionnaire/start" and self.busy:
            raise script.ActiveSessionError("old")
        return super().post(path, body or {})


def test_unfinished_audit_is_only_closed_when_asked():
    with pytest.raises(script.ScriptError, match="--abandon-active"):
        script.run(_BusyApi("hni", FAKE), track="hni", profile="high-risk", user_id="u1", pause=0)

    result = script.run(
        _BusyApi("hni", FAKE),
        track="hni",
        profile="high-risk",
        user_id="u1",
        abandon_active=True,
        pause=0,
    )
    assert result.completed


def test_open_audit_link_names_the_session(capsys):
    """A bare /questionnaire link shows the track picker, which starts a new audit."""
    result = script.Result(session_id="abc-123", track="hni", answered=3)
    script._print_result(result, "http://localhost:3000")

    assert (
        "http://localhost:3000/questionnaire?session=abc-123&track=hni" in capsys.readouterr().out
    )
