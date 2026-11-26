"""Bounded fan-out for per-finding Gemini calls."""

import asyncio
from collections.abc import Awaitable, Callable, Sequence
from typing import TypeVar

from report.constants import GEMINI_REPORT_CONCURRENCY

T = TypeVar("T")
R = TypeVar("R")


async def map_bounded(items: Sequence[T], fn: Callable[[T], Awaitable[R]]) -> list[R]:
    """Run fn over items, at most GEMINI_REPORT_CONCURRENCY at once; keeps input order."""
    semaphore = asyncio.Semaphore(GEMINI_REPORT_CONCURRENCY)

    async def run(item: T) -> R:
        async with semaphore:
            return await fn(item)

    return list(await asyncio.gather(*(run(item) for item in items)))
