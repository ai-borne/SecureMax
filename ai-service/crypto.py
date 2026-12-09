"""
AES-256-GCM authenticated encryption for PII at rest.
Key derived from Settings.encryption_key via HKDF-SHA256.

S5: `KeyRing` tags every new ciphertext with the id of the key that wrote it, so the
key can be rotated: set the new key as ENCRYPTION_KEY and the old one as
ENCRYPTION_KEY_PREVIOUS, re-encrypt, then drop the previous key. Ciphertext written
before S5 is untagged ("legacy") and is tried against the configured keys.
"""

import base64
import hashlib
import os
import re
from collections.abc import Callable
from typing import TypeAlias, TypeVar

from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

from constants import HKDF_INFO, HKDF_SALT

_NONCE_BYTES = 12
_KEY_LENGTH = 32
_KEY_ID_HEX = 8
_TEXT_TAG = re.compile(rf"^k([0-9a-f]{{{_KEY_ID_HEX}}}):(.+)$", re.DOTALL)
_BYTES_MAGIC = b"\x00SMXK"
_BYTES_HEADER = len(_BYTES_MAGIC) + _KEY_ID_HEX // 2
_T = TypeVar("_T")


def derive_key(raw_key: str) -> bytes:
    """Derive a 32-byte AES key from the raw config string using HKDF-SHA256."""
    if not raw_key:
        raise ValueError("ENCRYPTION_KEY must not be blank — set it in .env")
    hkdf = HKDF(
        algorithm=hashes.SHA256(),
        length=_KEY_LENGTH,
        salt=HKDF_SALT,
        info=HKDF_INFO,
    )
    return hkdf.derive(raw_key.encode("utf-8"))


def encrypt(plaintext: str, key: "Key") -> str:
    """Encrypt plaintext with AES-256-GCM. Returns base64-encoded nonce+ciphertext."""
    if isinstance(key, KeyRing):
        return key.encrypt(plaintext)
    nonce = os.urandom(_NONCE_BYTES)
    aesgcm = AESGCM(key)
    ct = aesgcm.encrypt(nonce, plaintext.encode("utf-8"), None)
    return base64.b64encode(nonce + ct).decode("ascii")


_MIN_CIPHERTEXT_BYTES = _NONCE_BYTES + 16  # nonce + AES-GCM tag minimum


def decrypt(ciphertext_b64: str, key: "Key") -> str:
    """Decrypt a base64-encoded AES-256-GCM payload."""
    if isinstance(key, KeyRing):
        return key.decrypt(ciphertext_b64)
    try:
        raw = base64.b64decode(ciphertext_b64)
    except Exception as exc:
        raise ValueError("Malformed ciphertext: invalid base64") from exc
    if len(raw) < _MIN_CIPHERTEXT_BYTES:
        raise ValueError(
            f"Malformed ciphertext: expected at least {_MIN_CIPHERTEXT_BYTES} bytes, got {len(raw)}"
        )
    nonce = raw[:_NONCE_BYTES]
    ct = raw[_NONCE_BYTES:]
    aesgcm = AESGCM(key)
    return aesgcm.decrypt(nonce, ct, None).decode("utf-8")


def encrypt_bytes(plaintext: bytes, key: "Key") -> bytes:
    """Encrypt raw bytes with AES-256-GCM. Returns nonce+ciphertext as raw
    bytes — suitable for BYTEA columns (no base64 overhead)."""
    if isinstance(key, KeyRing):
        return key.encrypt_bytes(plaintext)
    nonce = os.urandom(_NONCE_BYTES)
    aesgcm = AESGCM(key)
    ct = aesgcm.encrypt(nonce, plaintext, None)
    return nonce + ct


def decrypt_bytes(ciphertext: bytes, key: "Key") -> bytes:
    """Decrypt raw AES-256-GCM bytes (nonce prefix, no base64 wrapper)."""
    if isinstance(key, KeyRing):
        return key.decrypt_bytes(ciphertext)
    if len(ciphertext) < _MIN_CIPHERTEXT_BYTES:
        raise ValueError(
            f"Malformed ciphertext: expected at least "
            f"{_MIN_CIPHERTEXT_BYTES} bytes, got {len(ciphertext)}"
        )
    nonce = ciphertext[:_NONCE_BYTES]
    ct = ciphertext[_NONCE_BYTES:]
    aesgcm = AESGCM(key)
    return aesgcm.decrypt(nonce, ct, None)


def key_id(raw_key: str) -> str:
    """Short public name of a key: 8 hex chars of SHA-256 (reveals nothing usable)."""
    return hashlib.sha256(raw_key.encode("utf-8")).hexdigest()[:_KEY_ID_HEX]


class KeyRing:
    """The current key (writes and reads) plus an optional previous key (reads only)."""

    def __init__(self, current: str, previous: str = "") -> None:
        if not current:
            raise ValueError("ENCRYPTION_KEY must not be blank — set it in .env")
        self.current_id = key_id(current)
        self._keys: dict[str, bytes] = {self.current_id: derive_key(current)}
        if previous and key_id(previous) != self.current_id:
            self._keys[key_id(previous)] = derive_key(previous)

    def _try_each(self, attempt: Callable[[bytes], _T], what: str, hint: str = "") -> _T:
        """Legacy (untagged) data: the current key first, then the previous one."""
        for key in self._keys.values():
            try:
                return attempt(key)
            except InvalidTag:
                continue
        raise ValueError(f"Cannot decrypt {what}: no key matches any configured key{hint}")

    # --- text (base64) ---

    def encrypt(self, plaintext: str) -> str:
        return f"k{self.current_id}:{encrypt(plaintext, self._keys[self.current_id])}"

    def decrypt(self, token: str) -> str:
        tagged = _TEXT_TAG.match(token)
        if tagged is None:
            return self._try_each(lambda k: decrypt(token, k), "ciphertext")
        kid, body = tagged.groups()
        if kid not in self._keys:
            raise ValueError(f"Cannot decrypt ciphertext: key id {kid} is not configured")
        return decrypt(body, self._keys[kid])

    def is_current(self, token: str) -> bool:
        tagged = _TEXT_TAG.match(token)
        return tagged is not None and tagged.group(1) == self.current_id

    # --- bytes (BYTEA) ---

    def encrypt_bytes(self, plaintext: bytes) -> bytes:
        header = _BYTES_MAGIC + bytes.fromhex(self.current_id)
        return header + encrypt_bytes(plaintext, self._keys[self.current_id])

    def _tagged_id(self, data: bytes) -> str | None:
        if data.startswith(_BYTES_MAGIC) and len(data) >= _BYTES_HEADER + _MIN_CIPHERTEXT_BYTES:
            return data[len(_BYTES_MAGIC) : _BYTES_HEADER].hex()
        return None

    def decrypt_bytes(self, data: bytes) -> bytes:
        kid = self._tagged_id(data)
        if kid in self._keys:
            try:
                return decrypt_bytes(data[_BYTES_HEADER:], self._keys[kid])
            except InvalidTag:
                pass  # a legacy nonce can start with the header bytes: fall through
        hint = f" (data names key id {kid})" if kid else ""
        return self._try_each(lambda k: decrypt_bytes(data, k), "data", hint)

    def is_current_bytes(self, data: bytes) -> bool:
        return self._tagged_id(data) == self.current_id


Key: TypeAlias = bytes | KeyRing  # a raw key means the untagged legacy format
