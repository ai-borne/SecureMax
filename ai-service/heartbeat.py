"""
Heartbeats for scheduled jobs (Better Stack). Each job pings its URL when it
succeeds and URL/fail when it fails; the service alerts on a failure ping or
when no ping arrives in time (job never ran). Heartbeat URLs carry a secret
token, so they are never logged. Empty URL = off.
"""

import logging

import httpx

logger = logging.getLogger(__name__)

HEARTBEAT_TIMEOUT_SECONDS = 10


async def ping(url: str, *, failed: bool = False, job: str = "job") -> None:
    """Report a job result. Never raises: a heartbeat outage must not fail the job."""
    if not url:
        return
    target = f"{url.rstrip('/')}/fail" if failed else url
    try:
        async with httpx.AsyncClient(timeout=HEARTBEAT_TIMEOUT_SECONDS) as client:
            response = await client.get(target)
            response.raise_for_status()
    except httpx.HTTPError as exc:
        logger.warning("Heartbeat for %s not delivered: %s", job, type(exc).__name__)
