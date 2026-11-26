"""
Tells the web app a report job finished so it can email the owner.
Only the job id is sent; the web app reads the status and recipient itself.
"""

import asyncio
import logging
import os

import httpx

from config import get_settings

logger = logging.getLogger(__name__)
_settings = get_settings()

NOTIFY_PATH = "/api/internal/report-notify"
# The web container may still be starting after a deploy.
RETRY_DELAYS_SECONDS = (2, 10, 30)
_TIMEOUT_SECONDS = 15


async def notify_report_finished(job_id: str) -> None:
    """Best effort: never raises, so it cannot change the outcome of a report."""
    base_url = _settings.web_internal_url
    if not base_url:
        logger.warning("report job %s not notified: WEB_INTERNAL_URL unset", job_id[:8])
        return

    headers = {"X-Service-Key": os.environ.get("AI_SERVICE_KEY", "")}
    for delay in (*RETRY_DELAYS_SECONDS, None):
        try:
            async with httpx.AsyncClient(timeout=_TIMEOUT_SECONDS) as client:
                response = await client.post(
                    f"{base_url}{NOTIFY_PATH}", json={"job_id": job_id}, headers=headers
                )
            response.raise_for_status()
            return
        except httpx.HTTPError as exc:
            logger.warning("report job %s notify failed: %s", job_id[:8], type(exc).__name__)
        if delay is not None:
            await asyncio.sleep(delay)
