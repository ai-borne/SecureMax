"""
Tells the web app a report job finished so it can email the owner.
Only the job id is sent; the web app reads the status and recipient itself.

The call is signed with its own secret (HMAC-SHA256 over "<unix time>.<body>"), not the
shared service key, so a leaked callback secret can do nothing but trigger that email.
"""

import asyncio
import hashlib
import hmac
import json
import logging
import time

import httpx

from config import get_settings

logger = logging.getLogger(__name__)
_settings = get_settings()

NOTIFY_PATH = "/api/internal/report-notify"
# The web container may still be starting after a deploy.
RETRY_DELAYS_SECONDS = (2, 10, 30)
_TIMEOUT_SECONDS = 15


def _signed_headers(secret: str, body: bytes) -> dict[str, str]:
    ts = str(int(time.time()))
    sig = hmac.new(secret.encode(), ts.encode() + b"." + body, hashlib.sha256).hexdigest()
    return {
        "Content-Type": "application/json",
        "X-Callback-Timestamp": ts,
        "X-Callback-Signature": sig,
    }


async def notify_report_finished(job_id: str) -> None:
    """Best effort: never raises, so it cannot change the outcome of a report."""
    base_url = _settings.web_internal_url
    if not base_url:
        logger.warning("report job %s not notified: WEB_INTERNAL_URL unset", job_id[:8])
        return

    secret = _settings.internal_callback_secret
    if not secret:
        logger.warning("report job %s not notified: INTERNAL_CALLBACK_SECRET unset", job_id[:8])
        return

    body = json.dumps({"job_id": job_id}).encode()
    for delay in (*RETRY_DELAYS_SECONDS, None):
        try:
            async with httpx.AsyncClient(timeout=_TIMEOUT_SECONDS) as client:
                response = await client.post(
                    f"{base_url}{NOTIFY_PATH}",
                    content=body,
                    headers=_signed_headers(secret, body),  # fresh timestamp on every attempt
                )
            response.raise_for_status()
            return
        except httpx.HTTPError as exc:
            logger.warning("report job %s notify failed: %s", job_id[:8], type(exc).__name__)
        if delay is not None:
            await asyncio.sleep(delay)
