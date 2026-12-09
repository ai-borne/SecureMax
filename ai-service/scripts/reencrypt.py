"""
Re-encrypt every encrypted column under the current ENCRYPTION_KEY (S5b, key rotation).

Dry run by default: scans every value and reports, writes nothing. `--apply` writes.
Runs as db_admin (MIGRATE_DATABASE_URL) by hand, never from the app: this is the second
Rule 15 exception (ciphertext replaced, plaintext unchanged). Steps: DEPLOY.md, "Rotating
ENCRYPTION_KEY". Engine and guarantees: ai-service/rotation.py.

    docker compose run --rm reencrypt                                 # dry run
    docker compose run --rm reencrypt python scripts/reencrypt.py --apply

Exit codes: 0 done (or dry run), 1 a value cannot be decrypted (nothing written),
2 values changed during the run (run again),
3 bad configuration (keys, DSN, or the database cannot be reached).
"""

import argparse
import asyncio
import logging
import sys
import time
from collections.abc import Awaitable, Callable
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import asyncpg  # noqa: E402

from config import Settings  # noqa: E402
from db import clean_database_dsn  # noqa: E402
from rotation import run  # noqa: E402
from rotation_targets import build_targets  # noqa: E402

logger = logging.getLogger("reencrypt")


def _positive(value: str) -> int:
    number = int(value)
    if number < 1:
        raise argparse.ArgumentTypeError("must be at least 1")
    return number


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Re-encrypt all data under ENCRYPTION_KEY.")
    parser.add_argument("--apply", action="store_true", help="write changes (default: dry run)")
    parser.add_argument("--batch-size", type=_positive, default=200, help="rows per transaction")
    return parser.parse_args(argv)


async def execute(
    args: argparse.Namespace,
    settings: Any,
    connect: Callable[[str], Awaitable[Any]] = asyncpg.connect,
) -> int:
    if not settings.migrate_database_url:
        logger.error("MIGRATE_DATABASE_URL (the db_admin DSN) must be set for this job")
        return 3
    try:
        targets = build_targets(settings.encryption_key, settings.encryption_key_previous)
    except ValueError as exc:  # names the variable, never its value
        logger.error("Bad key configuration: %s", exc)
        return 3
    try:
        conn = await connect(clean_database_dsn(settings.migrate_database_url))
    except Exception as exc:  # exit 1 means "undecryptable data", so never let this look like it
        logger.error("Cannot connect to the database (%s)", type(exc).__name__)  # never the DSN
        return 3
    try:
        return await run(conn, targets, apply=args.apply, batch_size=args.batch_size)
    finally:
        await conn.close()


def main(argv: list[str]) -> int:
    logging.Formatter.converter = time.gmtime  # timestamps in UTC
    logging.basicConfig(
        level=logging.INFO, stream=sys.stdout, format="%(asctime)sZ %(levelname)s %(message)s"
    )
    # Settings(), not get_settings(): that one enforces the app's production settings (app DB URLs,
    # Gemini key, AI mode), which this job does not use. execute() checks what the job needs.
    return asyncio.run(execute(parse_args(argv), Settings()))


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
