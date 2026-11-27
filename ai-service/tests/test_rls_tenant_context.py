"""RLS tenant context (Step 2): every tenant-table route runs under the caller's
tenant, admin routes explicitly bypass, and the context never leaks.

Policy enforcement itself is proven against live Postgres by scripts/rls-verify.sql;
these tests prove the app actually sets the context those policies key on.
"""

from contextlib import asynccontextmanager

import pytest

import db
from db import get_bypass_db, get_db, get_user_db, tenant_context


class _RecordingConn:
    def __init__(self) -> None:
        self.calls: list[tuple[str, tuple]] = []

    async def execute(self, sql: str, *args) -> None:
        self.calls.append((sql, args))

    def settings(self, name: str) -> list[str]:
        return [args[0] for sql, args in self.calls if f"'{name}'" in sql]


async def test_tenant_context_sets_user_then_clears():
    conn = _RecordingConn()
    async with tenant_context(conn, "user_A"):
        assert conn.settings("app.current_user_id") == ["user_A"]
    assert conn.settings("app.current_user_id") == ["user_A", ""]


async def test_tenant_context_clears_even_when_body_raises():
    conn = _RecordingConn()
    with pytest.raises(RuntimeError):
        async with tenant_context(conn, "user_A"):
            raise RuntimeError("boom")
    assert conn.settings("app.current_user_id")[-1] == ""


async def test_missing_user_id_fails_closed_to_empty_tenant():
    conn = _RecordingConn()
    async with tenant_context(conn, None):  # type: ignore[arg-type]
        pass
    assert conn.settings("app.current_user_id")[0] == ""


async def test_bypass_db_uses_admin_pool_and_sets_no_session_flag():
    """Cross-tenant access comes from the app_admin login role, not a setting any
    connection could forge."""
    admin_conn, user_conn = _RecordingConn(), _RecordingConn()

    class _Pool:
        def __init__(self, conn):
            self.conn = conn

        @asynccontextmanager
        async def acquire(self):
            yield self.conn

    class _Req:
        class app:  # noqa: N801
            class state:  # noqa: N801
                pool = _Pool(user_conn)
                admin_pool = _Pool(admin_conn)

    gen = get_bypass_db(_Req())  # type: ignore[arg-type]
    assert await gen.__anext__() is admin_conn
    with pytest.raises(StopAsyncIteration):
        await gen.__anext__()
    assert admin_conn.calls == []
    assert not hasattr(db, "rls_bypass")


async def test_get_user_db_binds_x_user_id_header():
    conn = _RecordingConn()

    class _Req:
        headers = {"X-User-Id": "user_B"}

    gen = get_user_db(_Req(), conn)  # type: ignore[arg-type]
    assert await gen.__anext__() is conn
    assert conn.settings("app.current_user_id") == ["user_B"]
    with pytest.raises(StopAsyncIteration):
        await gen.__anext__()
    assert conn.settings("app.current_user_id") == ["user_B", ""]


# ── Route wiring guard ──────────────────────────────────────────────────────


def _db_dependencies(route) -> set:
    found = set()
    stack = list(route.dependant.dependencies)
    while stack:
        dep = stack.pop()
        if dep.call in (get_db, get_user_db, get_bypass_db):
            found.add(dep.call)
            if dep.call is not get_db:
                continue  # get_db beneath a wrapper is expected
        stack.extend(dep.dependencies)
    return found


def _routes(prefix: str):
    # Read the routers themselves: newer FastAPI no longer copies included
    # routes onto app.routes.
    from routers.questionnaire import router as questionnaire_router
    from routers.report import router as report_router

    router = {"/questionnaire": questionnaire_router, "/report": report_router}[prefix]
    return [r for r in router.routes if getattr(r, "path", "").startswith(prefix)]


@pytest.mark.parametrize("prefix", ["/questionnaire", "/report"])
def test_user_routes_use_tenant_scoped_connection(prefix):
    routes = [r for r in _routes(prefix) if not r.path.endswith("/admin-regenerate")]
    assert routes, f"no routes found under {prefix}"
    for route in routes:
        assert _db_dependencies(route) == {get_user_db}, route.path


def test_admin_regenerate_uses_explicit_bypass():
    (route,) = [r for r in _routes("/report") if r.path.endswith("/admin-regenerate")]
    assert _db_dependencies(route) == {get_bypass_db}


# ── Background report job runs as the session owner ─────────────────────────


async def test_background_report_job_runs_under_session_owner(monkeypatch):
    import report.background as bg

    owners: list[str] = []

    @asynccontextmanager
    async def _fake_acquire(pool, user_id):
        owners.append(user_id)
        yield _RecordingConn()

    monkeypatch.setattr(bg, "acquire_for_tenant", _fake_acquire)
    monkeypatch.setattr(bg, "_enc_key", None)  # short path: marks job failed
    monkeypatch.setattr(bg.rpt_repo, "update_job_status", _noop_async)

    await bg.generate_report_background(None, "job1", "sess1", {"user_id": "owner_X"}, [])
    assert owners == ["owner_X"]
    assert db.acquire_for_tenant is not _fake_acquire  # real helper untouched


async def _noop_async(*_args, **_kwargs) -> None:
    return None
