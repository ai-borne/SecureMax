"""S5b: the command-line wrapper around rotation.run (scripts/reencrypt.py)."""

import importlib.util
import logging
from argparse import Namespace
from pathlib import Path
from types import SimpleNamespace

import asyncpg
import pytest

from api_key_crypto import ApiKeyRing
from tests.conftest import _DSN, TEST_SCHEMA

_SPEC = importlib.util.spec_from_file_location(
    "reencrypt_script", Path(__file__).resolve().parent.parent / "scripts" / "reencrypt.py"
)
script = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(script)

OLD, NEW = "a" * 64, "b" * 64


def _settings(**kw):
    base = {
        "migrate_database_url": "postgresql://x@localhost/x",
        "encryption_key": NEW,
        "encryption_key_previous": OLD,
    }
    return SimpleNamespace(**{**base, **kw})


async def test_refuses_without_the_admin_dsn(caplog) -> None:
    with caplog.at_level(logging.ERROR):
        code = await script.execute(
            Namespace(apply=False, batch_size=50), _settings(migrate_database_url="")
        )
    assert code == 3
    assert "MIGRATE_DATABASE_URL" in caplog.text


async def test_refuses_a_bad_key_without_logging_it(caplog) -> None:
    secret = "not-hex-" + "z" * 56
    with caplog.at_level(logging.ERROR):
        code = await script.execute(
            Namespace(apply=False, batch_size=50), _settings(encryption_key=secret)
        )
    assert code == 3
    assert "ENCRYPTION_KEY" in caplog.text
    assert secret not in caplog.text


async def test_end_to_end_against_the_test_schema() -> None:
    conn = await asyncpg.connect(_DSN)
    await conn.execute(f"SET search_path TO {TEST_SCHEMA}, public")
    await conn.execute(
        """CREATE TABLE IF NOT EXISTS api_keys (id TEXT PRIMARY KEY, provider TEXT DEFAULT 'g',
             key_name_encrypted TEXT NOT NULL, key_encrypted TEXT NOT NULL,
             status TEXT DEFAULT 'active')"""
    )
    await conn.execute("TRUNCATE api_keys")
    old = ApiKeyRing(OLD)
    await conn.execute(
        "INSERT INTO api_keys (id, key_name_encrypted, key_encrypted) VALUES ('k', $1, $2)",
        old.encrypt("name"),
        old.encrypt("sk-live"),
    )

    async def connect(_dsn):  # the script gets the test schema, never the real public one
        c = await asyncpg.connect(_DSN)
        await c.execute(f"SET search_path TO {TEST_SCHEMA}, public")
        return c

    try:
        code = await script.execute(
            Namespace(apply=True, batch_size=50), _settings(), connect=connect
        )
        assert code == 0
        row = await conn.fetchrow("SELECT key_encrypted FROM api_keys WHERE id = 'k'")
        assert ApiKeyRing(NEW).decrypt(row["key_encrypted"]) == "sk-live"  # NEW alone opens it
    finally:
        await conn.execute("DROP TABLE IF EXISTS api_keys")
        await conn.close()


def test_apply_is_off_unless_asked() -> None:
    assert script.parse_args([]).apply is False
    assert script.parse_args(["--apply"]).apply is True


@pytest.mark.parametrize("value", ["0", "-5", "abc"])
def test_batch_size_must_be_a_positive_number(value) -> None:
    with pytest.raises(SystemExit):
        script.parse_args(["--batch-size", value])


# --- production-like environment (found on the first production dry run, 2026-12-09) ---------

_SCRIPT = Path(__file__).resolve().parent.parent / "scripts" / "reencrypt.py"


def _run_script(tmp_path, **env):
    """Run the real script like the compose service does: no ALLOW_INSECURE_LOCAL, no app DB URLs,
    no .env file (cwd is empty), only what .env.docker plus the service block provide."""
    import os
    import subprocess
    import sys

    keep = {k: v for k, v in os.environ.items() if k in ("PATH", "HOME", "LANG")}
    return subprocess.run(  # noqa: S603 - our own script and interpreter, fixed arguments
        [sys.executable, str(_SCRIPT)],
        env={**keep, "ENCRYPTION_KEY": NEW, **env},
        cwd=tmp_path,
        capture_output=True,
        text=True,
        timeout=60,
    )


def test_does_not_demand_the_apps_production_settings(tmp_path) -> None:
    """get_settings() requires DATABASE_URL, ADMIN_DATABASE_URL and a Gemini key in production;
    this job needs none of them. Without a DSN it must fail on ITS OWN message (exit 3)."""
    result = _run_script(tmp_path)
    assert "DATABASE_URL, ADMIN_DATABASE_URL" not in result.stdout + result.stderr
    assert result.returncode == 3, result.stdout + result.stderr
    assert "MIGRATE_DATABASE_URL" in result.stdout


def test_an_unreachable_database_is_a_config_error_not_a_data_error(tmp_path) -> None:
    """Exit 1 means 'a value cannot be decrypted'; a connection problem must not look like that,
    and the DSN (with its password) must never be printed."""
    dsn = "postgresql://postgres:hunter2-secret@127.0.0.1:1/db"
    result = _run_script(tmp_path, MIGRATE_DATABASE_URL=dsn)
    output = result.stdout + result.stderr
    assert result.returncode == 3, output
    assert "connect" in output.lower()
    assert "hunter2-secret" not in output
