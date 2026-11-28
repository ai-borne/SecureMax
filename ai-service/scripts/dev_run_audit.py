"""
LOCAL DEVELOPMENT ONLY: fill in an audit through the real API, then build the report.

    python scripts/dev_run_audit.py --email you@example.com --track hni
    python scripts/dev_run_audit.py --email you@example.com --track hni --stop-before 3

Uses the same endpoints as the web app, so scoring, encryption and the audit
trail are all exercised. Refuses to run against anything but this machine, and
refuses to spend real Gemini credits unless --allow-real-ai is given.
"""

import argparse
import asyncio
import json
import os
import sys
import time
from dataclasses import dataclass, field
from pathlib import Path
from urllib.parse import urlsplit

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import asyncpg  # noqa: E402
import httpx  # noqa: E402
from dotenv import dotenv_values  # noqa: E402

from config import get_settings  # noqa: E402
from db import clean_database_dsn  # noqa: E402

AI_ROOT = Path(__file__).resolve().parent.parent
ANSWERS_DIR = AI_ROOT.parent / "tests" / "e2e" / "golden_sessions"
LOCAL_HOSTS = {"localhost", "127.0.0.1", "::1"}
TEXT_ANSWER = "Dev Test"
# Seconds between requests; also keeps well clear of any rate limit.
DEFAULT_PAUSE = 0.05
REPORT_TIMEOUT_SECONDS = 600
MAX_QUESTIONS = 200


class ScriptError(Exception):
    """A problem to show to the developer without a traceback."""


class ActiveSessionError(ScriptError):
    def __init__(self, session_id: str) -> None:
        super().__init__(f"Unfinished audit {session_id}")
        self.session_id = session_id


@dataclass
class Result:
    session_id: str
    track: str
    answered: int = 0
    completed: bool = False
    report_id: str | None = None
    filled_in: list[str] = field(default_factory=list)


class Api:
    """Minimal client for a *local* AI service."""

    def __init__(self, base_url: str, *, service_key: str, user_id: str) -> None:
        if urlsplit(base_url).hostname not in LOCAL_HOSTS:
            raise ScriptError(f"Refusing {base_url}: this script only talks to local services")
        self._http = httpx.Client(
            base_url=base_url,
            headers={"X-Service-Key": service_key, "X-User-Id": user_id},
            timeout=60,
        )

    def get(self, path: str) -> dict:
        return self._read(self._http.get(path))

    def post(self, path: str, body: dict | None = None) -> dict:
        return self._read(self._http.post(path, json=body))

    @staticmethod
    def _read(response: httpx.Response) -> dict:
        if response.status_code == 409:
            detail = response.json().get("detail")
            if isinstance(detail, dict) and "session_id" in detail:
                raise ActiveSessionError(detail["session_id"])
        if response.is_error:
            raise ScriptError(
                f"{response.request.url.path}: {response.status_code} {response.text}"
            )
        return response.json()


def load_answers(track: str, profile: str) -> dict:
    path = ANSWERS_DIR / f"{track}-{profile}.json"
    if not path.exists():
        raise ScriptError(f"No answer profile '{track}-{profile}' in {ANSWERS_DIR}")
    return {a["question_id"]: a["answer"] for a in json.loads(path.read_text())["answers"]}


def pick_answer(question: dict, scripted: dict) -> tuple[str | list[str], bool]:
    """The profile's answer if the question still accepts it, else a stand-in."""
    options = question.get("options") or []
    multi = question["question_type"] == "multi_choice"
    answer = scripted.get(question["id"])
    if answer is not None:
        values = answer if isinstance(answer, list) else [answer]
        if not options or all(v in options for v in values):
            return (values if multi else values[0]), True
    if not options:
        return TEXT_ANSWER, False
    return ([options[0]] if multi else options[0]), False


def _answer_until_done(
    api: Api, result: Result, question: dict, scripted: dict, limit: int | None, pause: float
) -> None:
    while not result.completed and result.answered != limit:
        if result.answered >= MAX_QUESTIONS:
            raise ScriptError("The questionnaire did not finish; is the graph looping?")
        answer, from_profile = pick_answer(question, scripted)
        if not from_profile:
            result.filled_in.append(question["id"])
        response = api.post(
            "/questionnaire/answer",
            {"session_id": result.session_id, "question_id": question["id"], "answer": answer},
        )
        result.answered += 1
        result.completed = response["is_complete"]
        question = response["next_question"]
        time.sleep(pause)


def _count_questions(track: str, scripted: dict) -> int:
    """Length of the path these answers take, using the same graph as the server."""
    from questionnaire import determine_next_node, get_entry_node_id, get_node_map

    nodes = get_node_map(track)
    current, count = get_entry_node_id(track), 0
    while current and not nodes[current].get("is_terminal") and count < MAX_QUESTIONS:
        answer, _ = pick_answer(nodes[current], scripted)
        current = determine_next_node(nodes[current], answer, nodes)
        count += 1
    return count


def _build_report(api: Api, session_id: str) -> str:
    report_id = api.post("/report/generate", {"session_id": session_id})["report_id"]
    deadline = time.monotonic() + REPORT_TIMEOUT_SECONDS
    while True:
        status = api.get(f"/report/{report_id}/status")["status"]
        if status == "completed":
            return report_id
        if status == "failed" or time.monotonic() > deadline:
            raise ScriptError(f"Report {report_id} {status}; see the AI service log")
        time.sleep(1)


def _start_session(api: Api, user_id: str, track: str, abandon_active: bool) -> dict:
    body = {"user_id": user_id, "track": track}
    try:
        return api.post("/questionnaire/start", body)
    except ActiveSessionError as exc:
        if not abandon_active:
            raise ScriptError(
                "An unfinished audit exists. Re-run with --abandon-active to close it."
            ) from exc
        api.post(f"/questionnaire/{exc.session_id}/abandon")
        return api.post("/questionnaire/start", body)


def run(
    api: Api,
    *,
    track: str,
    profile: str,
    user_id: str,
    stop_before: int = 0,
    report: bool = True,
    allow_real_ai: bool = False,
    abandon_active: bool = False,
    pause: float = DEFAULT_PAUSE,
) -> Result:
    # Ask the running server, not our own .env: it may have been started differently.
    mode = api.get("/health").get("ai_mode", "live")
    if mode != "fake" and not allow_real_ai:
        raise ScriptError(
            f"The AI service is in '{mode}' mode and would spend Gemini credits. "
            "Restart it with AI_MODE=fake, or pass --allow-real-ai."
        )
    scripted = load_answers(track, profile)
    limit = max(_count_questions(track, scripted) - stop_before, 0) if stop_before else None

    start = _start_session(api, user_id, track, abandon_active)
    result = Result(session_id=start["session_id"], track=track)
    _answer_until_done(api, result, start["first_question"], scripted, limit, pause)
    if result.completed and report:
        result.report_id = _build_report(api, result.session_id)
    return result


async def _find_user_id(database_url: str, email: str) -> str:
    if urlsplit(database_url).hostname not in LOCAL_HOSTS:
        raise ScriptError("DATABASE_URL does not point at a local database")
    conn = await asyncpg.connect(clean_database_dsn(database_url))
    try:
        user_id = await conn.fetchval("SELECT id FROM users WHERE email = $1", email)
    finally:
        await conn.close()
    if not user_id:
        raise ScriptError(f"No local user {email}. Sign in once at http://localhost:3000 first.")
    return user_id


def _print_result(result: Result, web_url: str) -> None:
    print(f"Answered {result.answered} questions (session {result.session_id}).")
    if result.filled_in:
        print(
            f"NOTE: {len(result.filled_in)} had no valid answer in the profile; "
            f"a stand-in was used: {', '.join(result.filled_in)}"
        )
    if result.report_id:
        print(f"Report summary:  {web_url}/report/{result.report_id}/summary")
        print(f"Report download: {web_url}/report/{result.report_id}/download")
    elif result.completed:
        print("Audit completed; no report requested.")
    else:
        # Must name the session: a bare /questionnaire starts a new audit over this one.
        link = f"{web_url}/questionnaire?session={result.session_id}&track={result.track}"
        print(f"Audit left open. Continue it at {link}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    parser.add_argument("--email", required=True, help="a user that exists in your local database")
    parser.add_argument("--track", choices=["hni", "enterprise"], default="hni")
    parser.add_argument("--profile", choices=["high-risk", "low-risk"], default="high-risk")
    parser.add_argument("--stop-before", type=int, default=0, help="leave the last N unanswered")
    parser.add_argument("--no-report", action="store_true")
    parser.add_argument("--allow-real-ai", action="store_true", help="spends Gemini credits")
    parser.add_argument("--abandon-active", action="store_true", help="close an unfinished audit")
    parser.add_argument("--ai-url", default="http://localhost:8000")
    parser.add_argument("--web-url", default="http://localhost:3000")
    args = parser.parse_args()

    os.chdir(AI_ROOT)  # so Settings finds ai-service/.env from any directory
    service_key = os.environ.get("AI_SERVICE_KEY") or dotenv_values(".env").get("AI_SERVICE_KEY")
    try:
        user_id = asyncio.run(_find_user_id(get_settings().database_url, args.email))
        api = Api(args.ai_url, service_key=service_key or "", user_id=user_id)
        result = run(
            api,
            track=args.track,
            profile=args.profile,
            user_id=user_id,
            stop_before=args.stop_before,
            report=not args.no_report,
            allow_real_ai=args.allow_real_ai,
            abandon_active=args.abandon_active,
        )
    except (ScriptError, httpx.HTTPError, OSError) as exc:
        sys.exit(f"ERROR: {exc}")
    _print_result(result, args.web_url)


if __name__ == "__main__":
    main()
