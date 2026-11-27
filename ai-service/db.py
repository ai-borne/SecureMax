"""
Database connection pool lifecycle for FastAPI.
Pool lives on app.state; injected into routes via Depends(get_db).
"""

from collections.abc import AsyncGenerator, AsyncIterator
from contextlib import asynccontextmanager
from urllib.parse import parse_qs, urlencode, urlparse, urlunparse

import asyncpg
from fastapi import Depends, Request

from config import Settings


def clean_database_dsn(raw_url: str) -> str:
    """Return an asyncpg-compatible DSN.

    Strips Prisma-only query params (e.g. schema=) that asyncpg rejects.
    """
    parsed = urlparse(raw_url.replace("+asyncpg", ""))
    params = {k: v for k, v in parse_qs(parsed.query).items() if k != "schema"}
    clean_query = urlencode({k: v[0] for k, v in params.items()})
    return urlunparse(parsed._replace(query=clean_query))


def parse_database_name(raw_url: str) -> str:
    """Extract the PostgreSQL database name from a DATABASE_URL."""
    parsed = urlparse(raw_url.replace("+asyncpg", ""))
    name = parsed.path.lstrip("/").split("?")[0]
    if not name:
        raise ValueError(f"Could not parse database name from URL: {raw_url!r}")
    return name


async def init_pool(settings: Settings) -> asyncpg.Pool:
    """Create an asyncpg connection pool. Called once at app startup."""
    dsn = clean_database_dsn(settings.get_write_url())
    return await asyncpg.create_pool(dsn, min_size=2, max_size=10)


async def init_admin_pool(settings: Settings) -> asyncpg.Pool:
    """Pool for cross-tenant work — app_admin role, the only one RLS lets see every user.

    Fails loud when unset: a fallback to app_user would see zero tenant rows.
    """
    url = settings.get_admin_url()
    if not url:
        raise RuntimeError("ADMIN_DATABASE_URL is not set (app_admin role connection)")
    return await asyncpg.create_pool(clean_database_dsn(url), min_size=1, max_size=3)


async def init_scraper_pool(settings: Settings) -> asyncpg.Pool:
    """Pool for the scraper pipeline — uses scraper_user role (threat_intel writes)."""
    dsn = clean_database_dsn(settings.get_scraper_url())
    return await asyncpg.create_pool(dsn, min_size=1, max_size=5)


async def get_db(request: Request) -> AsyncGenerator[asyncpg.Connection, None]:
    """FastAPI dependency — acquires a connection from the pool for one request."""
    pool: asyncpg.Pool = request.app.state.pool
    async with pool.acquire() as conn:
        yield conn


# ── Row-Level Security tenant context (migration 20261127120000_rls_admin_roles) ──
# Session-level set_config (is_local=false) so autocommit semantics are
# unchanged; always cleared in `finally` (and asyncpg's RESET ALL on release).
_SET_USER = "SELECT set_config('app.current_user_id', $1, false)"


@asynccontextmanager
async def tenant_context(conn: asyncpg.Connection, user_id: str) -> AsyncIterator[None]:
    """Restrict tenant-table queries on `conn` to rows owned by `user_id`.

    An empty user_id matches no rows (fail closed).
    """
    await conn.execute(_SET_USER, user_id or "")
    try:
        yield
    finally:
        await conn.execute(_SET_USER, "")


@asynccontextmanager
async def acquire_for_tenant(pool: asyncpg.Pool, user_id: str) -> AsyncIterator[asyncpg.Connection]:
    """pool.acquire() + tenant_context — for background jobs with no request."""
    async with pool.acquire() as conn, tenant_context(conn, user_id):
        yield conn


async def get_user_db(
    request: Request,
    conn: asyncpg.Connection = Depends(get_db),  # noqa: B008
) -> AsyncGenerator[asyncpg.Connection, None]:
    """get_db bound to the caller's tenant (X-User-Id, set by Next.js from the
    authenticated session). Use for every route touching audit_sessions,
    session_events or report_artifacts on behalf of a user."""
    async with tenant_context(conn, request.headers.get("X-User-Id", "")):
        yield conn


async def get_bypass_db(request: Request) -> AsyncGenerator[asyncpg.Connection, None]:
    """Cross-tenant connection (app_admin role) — admin-only routes, service-key
    authenticated. There is no session setting that switches RLS off: only this
    pool's role has the admin policy (migration 20261127120000_rls_admin_roles)."""
    pool: asyncpg.Pool = request.app.state.admin_pool
    async with pool.acquire() as conn:
        yield conn
