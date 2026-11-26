"""
Timing logs for report generation stages.

Only the "report" logger is raised to INFO: enabling it on the root logger would
also print third-party request URLs. Log ids and durations only — never answers.
"""

import logging
import time
from collections.abc import Iterator
from contextlib import contextmanager

logger = logging.getLogger("report")
logger.setLevel(logging.INFO)
if not logger.handlers:
    _handler = logging.StreamHandler()
    _handler.setFormatter(logging.Formatter("%(levelname)s:     %(message)s"))
    logger.addHandler(_handler)


@contextmanager
def log_stage(stage: str, session_id: str) -> Iterator[None]:
    """Log when a stage starts and how long it took, so a stuck stage is visible."""
    prefix = f"report {session_id[:8]} stage={stage}"
    logger.info("%s started", prefix)
    start = time.monotonic()
    try:
        yield
    except BaseException:
        logger.info("%s failed after %.1fs", prefix, time.monotonic() - start)
        raise
    logger.info("%s done in %.1fs", prefix, time.monotonic() - start)
