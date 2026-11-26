"""
Startup recovery for report jobs interrupted by a restart.

Jobs run as in-process background tasks, so at startup nothing can still be
working on a pending or processing job. Assumes a single FastAPI instance.
"""

import asyncpg

from db import rls_bypass
from report.constants import (
    REPORT_JOB_COMPLETED,
    REPORT_JOB_FAILED,
    REPORT_JOB_PENDING,
    REPORT_JOB_PROCESSING,
)

ERR_INTERRUPTED = "Interrupted by a service restart"


async def recover_interrupted_jobs(pool: asyncpg.Pool) -> list[str]:
    """Settle unfinished jobs and return their ids so owners can be told."""
    unfinished = [REPORT_JOB_PENDING, REPORT_JOB_PROCESSING]
    # RLS bypass: this runs for every owner, with no request user.
    async with pool.acquire() as conn, rls_bypass(conn), conn.transaction():
        # A stored artifact means the work finished before the restart.
        completed = await conn.fetch(
            """
            UPDATE report_jobs j SET status = $1, error_message = NULL, updated_at = NOW()
            WHERE j.status = ANY($2)
              AND EXISTS (SELECT 1 FROM report_artifacts a WHERE a.session_id = j.session_id)
            RETURNING j.id, j.session_id
            """,
            REPORT_JOB_COMPLETED,
            unfinished,
        )
        await conn.execute(
            "UPDATE audit_sessions SET report_ready = TRUE, updated_at = NOW() WHERE id = ANY($1)",
            [row["session_id"] for row in completed],
        )
        failed = await conn.fetch(
            """
            UPDATE report_jobs SET status = $1, error_message = $2, updated_at = NOW()
            WHERE status = ANY($3)
            RETURNING id
            """,
            REPORT_JOB_FAILED,
            ERR_INTERRUPTED,
            unfinished,
        )
    return [row["id"] for row in (*completed, *failed)]
