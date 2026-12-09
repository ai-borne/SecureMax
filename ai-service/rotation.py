"""
S5b: encryption-key rotation engine (driven by scripts/reencrypt.py).

Rule 15 exception (decided 2026-12-09): the audit trail may be re-encrypted, never changed.
The job replaces ciphertext with the same plaintext under the current key. Guarantees:
  * Preflight: every value is checked to decrypt BEFORE any write; one bad value aborts all.
  * Each new value is decrypted again and compared with the plaintext before it is written.
  * Writes are compare-and-swap: a value (or an erasure) changed since it was read is never
    overwritten; the row is skipped and the run reports that it must be repeated.
  * Rows erased under DPDP (anonymised_at set) hold plain "[ERASED]", not ciphertext: excluded.
  * Logs carry counts, table names and row ids only: never values or key material.
Exit codes (see run): 0 done or dry run, 1 a value cannot be decrypted, 2 re-run needed.
"""

import logging
from collections.abc import Awaitable, Callable
from dataclasses import dataclass, field
from typing import Any

from rotation_targets import Codec, Target

logger = logging.getLogger(__name__)

_MAX_IDS_LOGGED = 20
AfterRead = Callable[[str, list[Any]], Awaitable[None]]  # test seam: after a page is read


class RotationError(Exception):
    """A value could not be re-encrypted safely; the run stops."""


@dataclass
class TableReport:
    table: str
    rows: int = 0
    values: int = 0
    current: int = 0
    stale: int = 0
    undecryptable: list[str] = field(default_factory=list)


@dataclass
class MigrateReport:
    updated: int = 0
    skipped_changed: int = 0


async def _fetch_page(conn: Any, target: Target, after: str, limit: int) -> list[Any]:
    cols = ", ".join(c.name for c in target.columns)
    # Table and column names are constants from build_targets, never user input.
    sql = (
        f"SELECT id, {cols} FROM {target.table} "  # noqa: S608
        f"WHERE ({target.where}) AND id > $1 ORDER BY id LIMIT $2"
    )
    return await conn.fetch(sql, after, limit)


def _classify(codec: Codec, value: Any) -> str:
    try:
        codec.decrypt(value)
    except Exception:  # any failure means this value cannot be read: report it, never guess
        return "bad"
    return "current" if codec.is_current(value) else "stale"


async def scan(conn: Any, target: Target, batch_size: int = 500) -> TableReport:
    """Read-only: classify every encrypted value as current, stale or undecryptable."""
    report = TableReport(target.table)
    after = ""
    while rows := await _fetch_page(conn, target, after, batch_size):
        after = rows[-1]["id"]
        for row in rows:
            report.rows += 1
            row_is_bad = False
            for column in target.columns:
                value = row[column.name]
                if value is None:
                    continue
                report.values += 1
                kind = _classify(column.codec, value)
                if kind == "bad":
                    row_is_bad = True
                elif kind == "current":
                    report.current += 1
                else:
                    report.stale += 1
            if row_is_bad:
                report.undecryptable.append(row["id"])
    return report


def _plan_row(target: Target, row: Any) -> dict[str, Any]:
    """New value for every stale column of this row, each verified to round-trip."""
    plan: dict[str, Any] = {}
    for column in target.columns:
        value = row[column.name]
        if value is None or column.codec.is_current(value):
            continue
        try:
            plaintext = column.codec.decrypt(value)
            new_value = column.codec.encrypt(plaintext)
            verified = column.codec.decrypt(new_value) == plaintext
        except Exception as exc:
            raise RotationError(f"{target.table} {row['id']}: cannot re-encrypt") from exc
        if not verified:
            raise RotationError(f"{target.table} {row['id']}: re-encrypted value did not verify")
        plan[column.name] = new_value
    return plan


async def _update_row(conn: Any, target: Target, row: Any, plan: dict[str, Any]) -> bool:
    """Compare-and-swap: True only if the row still holds exactly the values that were read."""
    params: list[Any] = [row["id"]]
    sets = []
    for name, new_value in plan.items():
        params.append(new_value)
        sets.append(f"{name} = ${len(params)}")
    unchanged = []
    for column in target.columns:
        params.append(row[column.name])
        unchanged.append(f"{column.name} IS NOT DISTINCT FROM ${len(params)}")
    # Table and column names are constants from build_targets, never user input.
    sql = (
        f"UPDATE {target.table} SET {', '.join(sets)} "  # noqa: S608
        f"WHERE id = $1 AND ({target.where}) AND {' AND '.join(unchanged)}"
    )
    return (await conn.execute(sql, *params)) == "UPDATE 1"


async def migrate(
    conn: Any, target: Target, batch_size: int = 200, after_read: AfterRead | None = None
) -> MigrateReport:
    """Re-encrypt every stale value of one table under the current key."""
    report = MigrateReport()
    after = ""
    while rows := await _fetch_page(conn, target, after, batch_size):
        after = rows[-1]["id"]
        if after_read is not None:
            await after_read(target.table, rows)
        async with conn.transaction():
            for row in rows:
                plan = _plan_row(target, row)
                if not plan:
                    continue
                if await _update_row(conn, target, row, plan):
                    report.updated += 1
                else:
                    report.skipped_changed += 1
    return report


def _log_report(report: TableReport) -> None:
    logger.info(
        "%s: rows=%d values=%d current=%d stale=%d undecryptable=%d",
        report.table, report.rows, report.values, report.current, report.stale,
        len(report.undecryptable),
    )  # fmt: skip


async def run(
    conn: Any,
    targets: list[Target],
    apply: bool,
    batch_size: int = 200,
    after_read: AfterRead | None = None,
) -> int:
    """Preflight, then (with apply) migrate and verify. Returns the process exit code."""
    logger.info("Key rotation %s started", "APPLY" if apply else "DRY RUN")
    reports = [await scan(conn, t) for t in targets]
    for report in reports:
        _log_report(report)
    bad = [r for r in reports if r.undecryptable]
    if bad:
        for report in bad:
            ids = report.undecryptable[:_MAX_IDS_LOGGED]
            logger.error(
                "%s: %d row(s) cannot be decrypted with the configured keys, ids %s. "
                "Nothing was written.",
                report.table, len(report.undecryptable), ids,
            )  # fmt: skip
        return 1
    stale = sum(r.stale for r in reports)
    if not apply:
        logger.info("Dry run: %d value(s) would be re-encrypted. Nothing was written.", stale)
        return 0

    try:
        for target in targets:
            result = await migrate(conn, target, batch_size, after_read)
            logger.info(
                "%s: updated=%d skipped_changed=%d", target.table, result.updated,
                result.skipped_changed,
            )  # fmt: skip
    except RotationError as exc:
        logger.error("Stopped: %s. Earlier batches stay committed; fix and re-run.", exc)
        return 1

    final = [await scan(conn, t) for t in targets]
    leftover = sum(r.stale + len(r.undecryptable) for r in final)
    if leftover:
        logger.warning(
            "%d value(s) are still not on the current key (changed during the run). "
            "Re-run before removing ENCRYPTION_KEY_PREVIOUS.", leftover,
        )  # fmt: skip
        return 2
    logger.info("Done: every value uses the current key. ENCRYPTION_KEY_PREVIOUS can be removed.")
    return 0
