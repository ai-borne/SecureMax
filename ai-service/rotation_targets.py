"""
S5b: what the rotation job re-encrypts, and in which format.

One `Target` per table with encrypted columns (see prisma/schema.prisma), each column with the
codec of the service that writes it: FastAPI text (session_events), FastAPI BYTEA (report PDFs),
Next.js text (api_keys). The engine that scans and migrates them is rotation.py.
"""

from dataclasses import dataclass
from typing import Any, Protocol

from api_key_crypto import ApiKeyRing
from crypto import KeyRing


class Codec(Protocol):
    def decrypt(self, value: Any) -> Any: ...
    def encrypt(self, plaintext: Any) -> Any: ...
    def is_current(self, value: Any) -> bool: ...


class TextCodec:
    """FastAPI text format (session_events)."""

    def __init__(self, ring: KeyRing) -> None:
        self._ring = ring

    def decrypt(self, value: str) -> str:
        return self._ring.decrypt(value)

    def encrypt(self, plaintext: str) -> str:
        return self._ring.encrypt(plaintext)

    def is_current(self, value: str) -> bool:
        return self._ring.is_current(value)


class BytesCodec:
    """FastAPI BYTEA format (report PDFs)."""

    def __init__(self, ring: KeyRing) -> None:
        self._ring = ring

    def decrypt(self, value: bytes) -> bytes:
        return self._ring.decrypt_bytes(bytes(value))

    def encrypt(self, plaintext: bytes) -> bytes:
        return self._ring.encrypt_bytes(plaintext)

    def is_current(self, value: bytes) -> bool:
        return self._ring.is_current_bytes(bytes(value))


class ApiCodec:
    """Next.js text format (api_keys)."""

    def __init__(self, ring: ApiKeyRing) -> None:
        self._ring = ring

    def decrypt(self, value: str) -> str:
        return self._ring.decrypt(value)

    def encrypt(self, plaintext: str) -> str:
        return self._ring.encrypt(plaintext)

    def is_current(self, value: str) -> bool:
        return self._ring.is_current(value)


@dataclass(frozen=True)
class Column:
    name: str
    codec: Codec


@dataclass(frozen=True)
class Target:
    table: str
    columns: tuple[Column, ...]
    where: str = "TRUE"  # rows that hold ciphertext; part of every SELECT and UPDATE


def build_targets(current: str, previous: str = "") -> list[Target]:
    """Every encrypted column in the database (see prisma/schema.prisma)."""
    ring, api_ring = KeyRing(current, previous), ApiKeyRing(current, previous)
    return [
        Target(
            "session_events",
            (
                Column("answer_encrypted", TextCodec(ring)),
                Column("ai_reasoning_encrypted", TextCodec(ring)),
            ),
            where="anonymised_at IS NULL",
        ),
        Target(
            "report_artifacts",
            (Column("pdf_encrypted", BytesCodec(ring)),),
            where="pdf_encrypted IS NOT NULL",
        ),
        Target(
            "api_keys",
            (
                Column("key_name_encrypted", ApiCodec(api_ring)),
                Column("key_encrypted", ApiCodec(api_ring)),
            ),
        ),
    ]
