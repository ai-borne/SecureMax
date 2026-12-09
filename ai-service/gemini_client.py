"""
Thin async wrapper around google-genai Client.
SSOT for all Gemini API calls: generation and embedding.
Retry with exponential backoff on transient failures.
"""

import asyncio
import hashlib
import logging
import random
import time
from collections.abc import Callable
from typing import TypeVar

from google import genai
from google.genai import errors as genai_errors

from config import Settings

logger = logging.getLogger(__name__)

_T = TypeVar("_T")
# HTTP statuses worth retrying: timeout, rate limit, and any server error. Every other
# API error (400 bad request, 401/403 key or permission, 402 credits, 404 model) cannot
# succeed on retry, so it fails at once instead of making users wait (N7).
_RETRYABLE_CODES = frozenset({408, 429})
_DEFAULT_MAX_RETRIES = 3
_DEFAULT_RETRY_DELAY = 1.0
_DEFAULT_GENERATION_MODEL = "models/gemini-2.5-pro"
_DEFAULT_EMBEDDING_MODEL = "models/gemini-embedding-2"
FAKE_AI_TEXT = "[FAKE AI — development placeholder] No model was called for this text."


class GeminiError(Exception):
    """Raised when a Gemini API call fails after exhausting retries."""


def _is_retryable(exc: Exception) -> bool:
    """API errors retry only for 408/429/5xx; anything else (network, empty reply) retries."""
    if isinstance(exc, genai_errors.APIError):
        return exc.code in _RETRYABLE_CODES or (exc.code or 0) >= 500
    return True


def _describe(exc: Exception | None) -> str:
    """Status code and status text only: safe to log and to send to Sentry."""
    if isinstance(exc, genai_errors.APIError):
        return f"code={exc.code} status={exc.status}"
    return f"type={type(exc).__name__}"


class GeminiClient:
    """Wraps genai.Client with retry logic. Thread-safe for sync calls,
    async methods dispatch to a thread pool via asyncio.to_thread."""

    def __init__(
        self,
        settings: Settings,
        *,
        max_retries: int = _DEFAULT_MAX_RETRIES,
        retry_delay: float = _DEFAULT_RETRY_DELAY,
    ) -> None:
        self._mode = settings.ai_mode
        if self._mode != "fake":
            if not settings.gemini_api_key:
                raise ValueError("GEMINI_API_KEY must be set in environment")
            self._client = genai.Client(api_key=settings.gemini_api_key)
        self._flash_model = settings.generation_model_fast
        self._dimensions = settings.embedding_dimensions
        self._max_retries = max_retries
        self._retry_delay = retry_delay

    def _call_with_retry(self, operation: str, call: Callable[[], _T]) -> _T:
        """Run `call`, retrying transient failures with linear backoff.

        A call that finally fails logs one ERROR carrying only the status code and
        status text (never the prompt or the provider's message): Sentry turns ERROR
        logs into events, which is how an admin learns that credits ran out (N7).
        """
        last_exc: Exception | None = None
        for attempt in range(1, self._max_retries + 1):
            try:
                return call()
            except Exception as exc:
                last_exc = exc
                logger.warning(
                    "Gemini %s attempt %d/%d failed: %s",
                    operation,
                    attempt,
                    self._max_retries,
                    exc,
                )
                if not _is_retryable(exc):
                    logger.error("Gemini %s failed, not retried: %s", operation, _describe(exc))
                    raise GeminiError(f"Gemini {operation} failed ({_describe(exc)})") from exc
                if attempt < self._max_retries:
                    time.sleep(self._retry_delay * attempt)
        logger.error("Gemini %s failed after retries: %s", operation, _describe(last_exc))
        raise GeminiError(
            f"Gemini {operation} failed after {self._max_retries} retries"
        ) from last_exc

    def _generate_sync(self, prompt: str, model: str = _DEFAULT_GENERATION_MODEL) -> str:
        """Synchronous generation with retry. Not for direct use in async code."""

        def call() -> str:
            response = self._client.models.generate_content(model=model, contents=prompt)
            text = response.text
            if not text:
                raise GeminiError("Empty or blocked response from Gemini")
            return text

        return self._call_with_retry("generation", call)

    def _embed_sync(self, text: str, model: str = _DEFAULT_EMBEDDING_MODEL) -> list[float]:
        """Synchronous embedding with retry. Not for direct use in async code."""

        def call() -> list[float]:
            result = self._client.models.embed_content(model=model, contents=text)
            if not result.embeddings:
                raise GeminiError("Empty embeddings returned from Gemini")
            return list(result.embeddings[0].values)

        return self._call_with_retry("embedding", call)

    async def generate(self, prompt: str, model: str = _DEFAULT_GENERATION_MODEL) -> str:
        """Async generation — dispatches to thread pool."""
        if self._mode == "fake":
            return FAKE_AI_TEXT
        if self._mode == "flash":
            model = self._flash_model
        return await asyncio.to_thread(self._generate_sync, prompt, model)

    async def embed(self, text: str, model: str = _DEFAULT_EMBEDDING_MODEL) -> list[float]:
        """Async embedding — dispatches to thread pool."""
        if self._mode == "fake":
            return self._fake_embedding(text)
        return await asyncio.to_thread(self._embed_sync, text, model)

    def _fake_embedding(self, text: str) -> list[float]:
        """Repeatable, non-zero stand-in vector. Similarity results are meaningless."""
        rng = random.Random(hashlib.sha256(text.encode()).digest())  # noqa: S311 - not security
        return [rng.uniform(-1.0, 1.0) for _ in range(self._dimensions)]
