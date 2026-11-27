"""
Error reporting to Sentry, with audit content kept on the server (Rule 14).

Answers are decrypted in memory during report generation, so nothing that can
hold them is sent: no frame locals, request bodies, headers, cookies, user
data, extra context or breadcrumbs. Only the error type, a PII-scrubbed
message and the stack (file / function / line) leave. Off when SENTRY_DSN is
unset (local dev, CI, tests).
"""

import re
from typing import TYPE_CHECKING, Any, cast

import sentry_sdk
from sentry_sdk.transport import Transport

from config import Settings

if TYPE_CHECKING:
    from sentry_sdk._types import DataCollectionUserOptions, Event

# Emails and phone-like digit runs (same patterns as src/lib/logger.ts)
_PII_PATTERNS = (
    re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"),
    re.compile(r"\b\d{10,15}\b"),
)
_REDACTED = "[REDACTED]"
_KEPT_REQUEST_KEYS = ("method", "url")
_OFF: Any = {"mode": "off"}
_DATA_COLLECTION: "DataCollectionUserOptions" = {
    "user_info": False,
    "cookies": _OFF,
    "http_headers": {"request": _OFF},
    "http_bodies": [],
    "url_query_params": _OFF,
    "gen_ai": {"inputs": False, "outputs": False},
    "database_query_data": False,
    "stack_frame_variables": False,
    "frame_context_lines": 0,
}


def _scrub(text: str) -> str:
    for pattern in _PII_PATTERNS:
        text = pattern.sub(_REDACTED, text)
    return text


def scrub_event(sentry_event: "Event", _hint: dict[str, Any]) -> "Event":
    """Strip everything but the error type, scrubbed message and stack."""
    event = cast(dict[str, Any], sentry_event)  # Event is a strict TypedDict
    for key in ("user", "extra", "breadcrumbs", "server_name"):
        event.pop(key, None)
    request = event.get("request")
    if request:
        event["request"] = {k: request[k] for k in _KEPT_REQUEST_KEYS if k in request}
    for exc in (event.get("exception") or {}).get("values", []):
        if exc.get("value"):
            exc["value"] = _scrub(exc["value"])
        for frame in (exc.get("stacktrace") or {}).get("frames", []):
            frame.pop("vars", None)
    logentry = event.get("logentry")
    if logentry:
        logentry.pop("params", None)
        if logentry.get("message"):
            logentry["message"] = _scrub(logentry["message"])
        if logentry.get("formatted"):
            logentry["formatted"] = _scrub(logentry["formatted"])
    return sentry_event


def init_sentry(settings: Settings, *, transport: Transport | None = None) -> None:
    """Start Sentry if SENTRY_DSN is set. `transport` is for tests only."""
    if not settings.sentry_dsn:
        return
    sentry_sdk.init(
        dsn=settings.sentry_dsn,
        environment=settings.sentry_environment,
        data_collection=_DATA_COLLECTION,
        max_request_body_size="never",
        max_breadcrumbs=0,
        traces_sample_rate=0,
        before_send=scrub_event,
        transport=transport,
    )
