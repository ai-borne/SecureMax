"""S5b: the re-encryption job's engine (rotation.py) against a real Postgres schema.

Rule 15 exception: the job may replace ciphertext, never content. What these tests pin down:
every value is checked to decrypt BEFORE anything is written; a value changed (or erased) by
someone else while the job runs is never overwritten; erased rows are left alone; the plaintext
is identical afterwards; nothing but the encrypted columns is touched.
"""

import asyncpg
import pytest

from api_key_crypto import ApiKeyRing
from crypto import KeyRing, decrypt, decrypt_bytes, derive_key, encrypt, encrypt_bytes
from rotation import migrate, run, scan
from rotation_targets import Column, Target, build_targets
from tests.conftest import _DSN, TEST_SCHEMA

OLD = "a" * 64
NEW = "b" * 64
OLD_RING, NEW_RING = KeyRing(OLD), KeyRing(NEW, previous=OLD)
OLD_API, NEW_API = ApiKeyRing(OLD), ApiKeyRing(NEW, previous=OLD)


@pytest.fixture
async def conn():
    c = await asyncpg.connect(_DSN)
    await c.execute(f"SET search_path TO {TEST_SCHEMA}, public")
    await c.execute(
        """CREATE TABLE IF NOT EXISTS api_keys (
             id TEXT PRIMARY KEY, provider TEXT NOT NULL DEFAULT 'gemini',
             key_name_encrypted TEXT NOT NULL, key_encrypted TEXT NOT NULL,
             status TEXT NOT NULL DEFAULT 'active')"""
    )
    await c.execute("TRUNCATE api_keys")
    await c.execute("INSERT INTO users (id) VALUES ('u1')")
    for n in range(1, 5):
        await c.execute("INSERT INTO audit_sessions (id, user_id) VALUES ($1, 'u1')", f"s{n}")
    yield c
    await c.execute("DROP TABLE IF EXISTS api_keys")
    await c.close()


def _targets(current=NEW, previous=OLD):
    return build_targets(current, previous)


async def _seed(c) -> None:
    legacy = encrypt("legacy answer", derive_key(OLD))
    events = [
        ("e1", "s1", "q1", legacy, OLD_RING.encrypt("old reasoning"), None),
        ("e2", "s2", "q1", OLD_RING.encrypt("old answer"), None, None),
        ("e3", "s3", "q1", NEW_RING.encrypt("new answer"), NEW_RING.encrypt("new why"), None),
        ("e4", "s4", "q1", "[ERASED]", None, "now"),  # DPDP erasure: plain text, not ciphertext
    ]
    for eid, sid, node, answer, why, erased in events:
        await c.execute(
            """INSERT INTO session_events (id, session_id, question_node_id, answer_encrypted,
                 ai_reasoning_encrypted, anonymised_at, cpp_citations)
               VALUES ($1,$2,$3,$4,$5, CASE WHEN $6::text IS NULL THEN NULL ELSE NOW() END,
                 '{"cpp": "CPP-01"}')""",
            eid,
            sid,
            node,
            answer,
            why,
            erased,
        )
    pdfs = {
        "s1": encrypt_bytes(b"%PDF legacy", derive_key(OLD)),
        "s2": OLD_RING.encrypt_bytes(b"%PDF old"),
        "s3": NEW_RING.encrypt_bytes(b"%PDF new"),
        "s4": None,
    }
    for sid, pdf in pdfs.items():
        await c.execute(
            """INSERT INTO report_artifacts (id, session_id, pdf_encrypted, audit_urgency_score,
                 peer_benchmark_percentile) VALUES ($1, $2, $3, 50, 50.0)""",
            f"r-{sid}",
            sid,
            pdf,
        )
    keys = [
        (
            "k1",
            "v1:" + _strip_tag(OLD_API.encrypt("name-1")),
            "v1:" + _strip_tag(OLD_API.encrypt("sk-1")),
        ),
        ("k2", OLD_API.encrypt("name-2"), OLD_API.encrypt("sk-2")),
        ("k3", NEW_API.encrypt("name-3"), NEW_API.encrypt("sk-3")),
    ]
    for kid, name, secret in keys:
        await c.execute(
            "INSERT INTO api_keys (id, key_name_encrypted, key_encrypted) VALUES ($1,$2,$3)",
            kid,
            name,
            secret,
        )


def _strip_tag(token: str) -> str:
    """`k<id>:iv:tag:data` -> `iv:tag:data`: the pre-S5 payload."""
    return token.split(":", 1)[1]


async def _snapshot(c) -> dict:
    out = {}
    for table in ("session_events", "report_artifacts", "api_keys"):
        out[table] = [tuple(r) for r in await c.fetch(f"SELECT * FROM {table} ORDER BY id")]  # noqa: S608
    return out


class TestScan:
    async def test_classifies_every_table(self, conn) -> None:
        await _seed(conn)
        by_table = {t.table: await scan(conn, t) for t in _targets()}
        ev, rep, api = (
            by_table["session_events"],
            by_table["report_artifacts"],
            by_table["api_keys"],
        )
        assert (ev.rows, ev.values, ev.current, ev.stale) == (3, 5, 2, 3)  # e4 (erased) excluded
        assert (rep.rows, rep.values, rep.current, rep.stale) == (3, 3, 1, 2)  # NULL pdf excluded
        assert (api.rows, api.values, api.current, api.stale) == (3, 6, 2, 4)
        assert not any(r.undecryptable for r in by_table.values())

    async def test_a_value_no_key_opens_is_reported_by_id_only(self, conn) -> None:
        await _seed(conn)
        await conn.execute("UPDATE session_events SET answer_encrypted = 'garbage' WHERE id = 'e2'")
        report = await scan(conn, _targets()[0])
        assert report.undecryptable == ["e2"]

    async def test_retired_previous_key_makes_old_rows_undecryptable(self, conn) -> None:
        await _seed(conn)
        report = await scan(conn, build_targets(NEW, "")[0])
        assert sorted(report.undecryptable) == ["e1", "e2"]


class TestRun:
    async def test_dry_run_writes_nothing(self, conn) -> None:
        await _seed(conn)
        before = await _snapshot(conn)
        assert await run(conn, _targets(), apply=False) == 0
        assert await _snapshot(conn) == before

    async def test_apply_moves_every_value_to_the_current_key_and_keeps_the_plaintext(
        self, conn
    ) -> None:
        await _seed(conn)
        assert await run(conn, _targets(), apply=True) == 0
        only_new = KeyRing(NEW)  # the previous key is gone: everything must open with NEW alone
        rows = {r["id"]: r for r in await conn.fetch("SELECT * FROM session_events")}
        assert decrypt(rows["e1"]["answer_encrypted"], only_new) == "legacy answer"
        assert decrypt(rows["e1"]["ai_reasoning_encrypted"], only_new) == "old reasoning"
        assert decrypt(rows["e2"]["answer_encrypted"], only_new) == "old answer"
        assert rows["e2"]["ai_reasoning_encrypted"] is None
        assert decrypt(rows["e3"]["answer_encrypted"], only_new) == "new answer"
        pdfs = {
            r["session_id"]: r["pdf_encrypted"]
            for r in await conn.fetch("SELECT * FROM report_artifacts")
        }
        assert decrypt_bytes(bytes(pdfs["s1"]), only_new) == b"%PDF legacy"
        assert decrypt_bytes(bytes(pdfs["s2"]), only_new) == b"%PDF old"
        assert pdfs["s4"] is None
        keys = {r["id"]: r for r in await conn.fetch("SELECT * FROM api_keys")}
        only_new_api = ApiKeyRing(NEW)
        assert only_new_api.decrypt(keys["k1"]["key_encrypted"]) == "sk-1"
        assert only_new_api.decrypt(keys["k2"]["key_name_encrypted"]) == "name-2"
        assert only_new_api.decrypt(keys["k3"]["key_encrypted"]) == "sk-3"

    async def test_nothing_but_the_encrypted_columns_changes(self, conn) -> None:
        await _seed(conn)
        before = await conn.fetch("SELECT * FROM session_events ORDER BY id")
        await run(conn, _targets(), apply=True)
        after = await conn.fetch("SELECT * FROM session_events ORDER BY id")
        for b, a in zip(before, after, strict=True):
            for col in b.keys():  # noqa: SIM118 - asyncpg Record iterates values, not names
                if col not in ("answer_encrypted", "ai_reasoning_encrypted"):
                    assert b[col] == a[col], f"{col} changed on {b['id']}"

    async def test_erased_rows_are_never_touched(self, conn) -> None:
        await _seed(conn)
        await run(conn, _targets(), apply=True)
        e4 = await conn.fetchrow("SELECT * FROM session_events WHERE id = 'e4'")
        assert e4["answer_encrypted"] == "[ERASED]"
        assert e4["ai_reasoning_encrypted"] is None
        assert e4["anonymised_at"] is not None

    async def test_second_run_has_nothing_to_do(self, conn) -> None:
        await _seed(conn)
        await run(conn, _targets(), apply=True)
        after_first = await _snapshot(conn)
        assert await run(conn, _targets(), apply=True) == 0
        assert await _snapshot(conn) == after_first

    async def test_one_bad_value_aborts_before_any_write_in_any_table(self, conn) -> None:
        await _seed(conn)
        await conn.execute("UPDATE api_keys SET key_encrypted = 'garbage' WHERE id = 'k2'")
        before = await _snapshot(conn)
        assert await run(conn, _targets(), apply=True) == 1
        assert await _snapshot(conn) == before, "something was written despite a bad row"

    async def test_nothing_to_do_without_stale_rows(self, conn) -> None:
        await conn.execute(
            "INSERT INTO api_keys (id, key_name_encrypted, key_encrypted) VALUES ('k', $1, $2)",
            NEW_API.encrypt("n"),
            NEW_API.encrypt("s"),
        )
        before = await _snapshot(conn)
        assert await run(conn, _targets(), apply=True) == 0
        assert await _snapshot(conn) == before


class _DriftingCodec:
    """Reads old values fine, but what it writes decrypts to something else."""

    def decrypt(self, value):
        return "something else" if value.startswith("bad-") else "plaintext"

    def encrypt(self, plaintext):
        return "bad-" + plaintext

    def is_current(self, value):
        return False


async def test_a_value_that_does_not_round_trip_is_never_written(conn) -> None:
    await conn.execute(
        "INSERT INTO api_keys (id, key_name_encrypted, key_encrypted) VALUES ('k', 'n', 's')"
    )
    target = Target("api_keys", (Column("key_encrypted", _DriftingCodec()),))
    before = await _snapshot(conn)
    assert await run(conn, [target], apply=True) == 1
    assert await _snapshot(conn) == before


class TestConcurrentChanges:
    """The job reads a page, then writes it. Anything changed in between must win.

    `after_read` is the job's test seam: it runs after a page is read, before it is written.
    """

    @staticmethod
    def _race(conn, sql: str, *args, only_table: str | None = None):
        async def after_read(table: str, _rows) -> None:
            if only_table is None or table == only_table:
                await conn.execute(sql, *args)

        return after_read

    async def test_a_value_changed_after_the_read_is_not_overwritten(self, conn) -> None:
        await _seed(conn)
        newer = OLD_RING.encrypt("answer edited while the job ran")
        race = self._race(
            conn, "UPDATE session_events SET answer_encrypted = $1 WHERE id = 'e2'", newer
        )
        report = await migrate(conn, _targets()[0], batch_size=50, after_read=race)
        e2 = await conn.fetchrow("SELECT answer_encrypted FROM session_events WHERE id = 'e2'")
        assert e2["answer_encrypted"] == newer, "the job overwrote a concurrent change"
        assert report.skipped_changed == 1
        assert report.updated == 1  # e1 was still migrated

    async def test_an_erasure_during_the_run_is_not_undone(self, conn) -> None:
        await _seed(conn)
        race = self._race(
            conn,
            "UPDATE session_events SET answer_encrypted = '[ERASED]', "
            "ai_reasoning_encrypted = NULL, anonymised_at = NOW() WHERE id = 'e1'",
        )
        await migrate(conn, _targets()[0], batch_size=50, after_read=race)
        e1 = await conn.fetchrow("SELECT * FROM session_events WHERE id = 'e1'")
        assert e1["answer_encrypted"] == "[ERASED]"
        assert e1["ai_reasoning_encrypted"] is None
        assert e1["anonymised_at"] is not None

    async def test_run_reports_failure_when_rows_are_still_stale_afterwards(self, conn) -> None:
        await _seed(conn)
        race = self._race(
            conn,
            "UPDATE api_keys SET key_encrypted = $1 WHERE id = 'k2'",
            OLD_API.encrypt("sk-2b"),
            only_table="api_keys",
        )
        # 2 = re-run needed: the previous key must not be removed yet.
        assert await run(conn, _targets(), apply=True, after_read=race) == 2
