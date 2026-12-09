"""
Python mirror of src/lib/encryption.ts: the format of the api_keys columns.

Only the key-rotation job (scripts/reencrypt.py) needs this: FastAPI never reads api_keys.
Formats: `k<8 hex key id>:<iv>:<tag>:<data>` (S5) and legacy `v1:iv:tag:data` / `iv:tag:data`,
all hex, AES-256-GCM with a 16-byte IV, key = the 64-hex-char env value used as raw bytes
(not HKDF-derived like crypto.py). Key id = first 8 hex of SHA-256 of the env string.
A drift from the TypeScript side is caught by golden strings in tests/test_api_key_crypto.py.
"""

import hashlib
import os
import re

from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

_IV_BYTES = 16
_TAG_BYTES = 16
_KEY_ID_HEX = 8
_LEGACY_PREFIX = "v1:"
_TAGGED = re.compile(rf"^k([0-9a-f]{{{_KEY_ID_HEX}}}):(.+)$", re.DOTALL)


def key_id(key_hex: str) -> str:
    return hashlib.sha256(key_hex.encode("utf-8")).hexdigest()[:_KEY_ID_HEX]


def _parse_key(key_hex: str, name: str) -> bytes:
    if len(key_hex) != 64:
        raise ValueError(f"{name} must be a 64-character hex string")
    try:
        return bytes.fromhex(key_hex)
    except ValueError as exc:
        raise ValueError(f"{name} must be a 64-character hex string") from exc


def _split(raw: str) -> tuple[bytes, bytes, bytes]:
    parts = raw.split(":")
    if len(parts) != 3 or not parts[0] or not parts[1]:
        raise ValueError("Invalid ciphertext format")
    try:
        return bytes.fromhex(parts[0]), bytes.fromhex(parts[1]), bytes.fromhex(parts[2])
    except ValueError as exc:
        raise ValueError("Invalid ciphertext format") from exc


def _open(key: bytes, iv: bytes, tag: bytes, data: bytes) -> str:
    return AESGCM(key).decrypt(iv, data + tag, None).decode("utf-8")


class ApiKeyRing:
    """Current key (writes and reads) plus an optional previous key (reads only)."""

    def __init__(self, current: str, previous: str = "") -> None:
        self.current_id = key_id(current)
        self._keys = {self.current_id: _parse_key(current, "ENCRYPTION_KEY")}
        if previous and key_id(previous) != self.current_id:
            self._keys[key_id(previous)] = _parse_key(previous, "ENCRYPTION_KEY_PREVIOUS")

    def encrypt(self, plaintext: str) -> str:
        iv = os.urandom(_IV_BYTES)
        sealed = AESGCM(self._keys[self.current_id]).encrypt(iv, plaintext.encode("utf-8"), None)
        data, tag = sealed[:-_TAG_BYTES], sealed[-_TAG_BYTES:]
        return f"k{self.current_id}:{iv.hex()}:{tag.hex()}:{data.hex()}"

    def decrypt(self, token: str) -> str:
        tagged = _TAGGED.match(token)
        if tagged is not None:
            iv, tag, data = _split(tagged.group(2))
            key = self._keys.get(tagged.group(1))
            if key is None:
                raise ValueError(f"Cannot decrypt: key id {tagged.group(1)} is not configured")
            return _open(key, iv, tag, data)
        # Legacy: written with the original key, now the current or the previous one.
        iv, tag, data = _split(token.removeprefix(_LEGACY_PREFIX))
        for key in self._keys.values():
            try:
                return _open(key, iv, tag, data)
            except InvalidTag:
                continue
        raise ValueError("Cannot decrypt: no key matches any configured key")

    def is_current(self, token: str) -> bool:
        tagged = _TAGGED.match(token)
        return tagged is not None and tagged.group(1) == self.current_id
