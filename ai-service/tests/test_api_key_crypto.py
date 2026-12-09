"""S5b: Python mirror of src/lib/encryption.ts (the api_keys format), for the rotation job.

The golden strings were produced by the real TypeScript module with ENCRYPTION_KEY = "a" * 64
(legacy: the pre-S5 algorithm; tagged: the S5 `encrypt()`), so a drift between the two
implementations fails here. The reverse direction (Python -> TypeScript) is asserted in
src/__tests__/encryption-keyring.test.ts.
"""

import pytest
from cryptography.exceptions import InvalidTag

from api_key_crypto import ApiKeyRing, key_id

KEY_A = "a" * 64
KEY_B = "b" * 64
GOLDEN_KEY_ID = "ffe054fe"
GOLDEN_LEGACY = (
    "v1:4a43c9c7e47fa84137f1eeb6bbb8fb16:85838fa5e528f3633956c823457969b7:"
    "c18c2b7086ac0b2a0edd9eea7c"
)
GOLDEN_TAGGED = (
    "kffe054fe:57d08a12fc58f2d58907db92542355a6:3b7edac8c6bf9c432502aece912df02a:"
    "b594bd5191bfd74cc4cb11b6f1"
)
PLAINTEXT = "golden-secret"


def test_key_id_matches_typescript() -> None:
    assert key_id(KEY_A) == GOLDEN_KEY_ID


def test_decrypts_what_typescript_wrote() -> None:
    ring = ApiKeyRing(KEY_A)
    assert ring.decrypt(GOLDEN_LEGACY) == PLAINTEXT  # v1: prefix
    assert ring.decrypt(GOLDEN_LEGACY.removeprefix("v1:")) == PLAINTEXT  # unversioned
    assert ring.decrypt(GOLDEN_TAGGED) == PLAINTEXT


def test_encrypt_format_matches_typescript() -> None:
    token = ApiKeyRing(KEY_A).encrypt(PLAINTEXT)
    kid, iv, tag, data = token.split(":")
    assert kid == f"k{GOLDEN_KEY_ID}"
    assert (len(iv), len(tag)) == (32, 32)  # 16-byte IV and tag, as hex
    assert ApiKeyRing(KEY_A).decrypt(token) == PLAINTEXT
    # Same field shapes as the TypeScript output.
    assert len(data) == len(GOLDEN_TAGGED.split(":")[3])


def test_legacy_decrypts_with_previous_key_and_is_not_current() -> None:
    ring = ApiKeyRing(KEY_B, previous=KEY_A)
    assert ring.decrypt(GOLDEN_LEGACY) == PLAINTEXT
    assert ring.is_current(GOLDEN_LEGACY) is False
    assert ring.is_current(GOLDEN_TAGGED) is False  # tagged with A, current is B
    assert ring.is_current(ring.encrypt(PLAINTEXT)) is True


def test_writes_with_the_current_key_only() -> None:
    token = ApiKeyRing(KEY_B, previous=KEY_A).encrypt(PLAINTEXT)
    assert token.startswith(f"k{key_id(KEY_B)}:")
    assert ApiKeyRing(KEY_B).decrypt(token) == PLAINTEXT


def test_legacy_fails_loudly_once_its_key_is_gone() -> None:
    with pytest.raises(ValueError, match="any configured key"):
        ApiKeyRing(KEY_B).decrypt(GOLDEN_LEGACY)


def test_tagged_with_a_retired_key_names_only_the_id() -> None:
    with pytest.raises(ValueError, match=GOLDEN_KEY_ID) as exc:
        ApiKeyRing(KEY_B).decrypt(GOLDEN_TAGGED)
    assert KEY_A not in str(exc.value)


def test_malformed_values_are_rejected_before_any_key_is_tried() -> None:
    ring = ApiKeyRing(KEY_A, previous=KEY_B)
    for bad in ("not-valid", f"k{GOLDEN_KEY_ID}:only-one-part", "a:b", ""):
        with pytest.raises(ValueError, match="Invalid ciphertext format"):
            ring.decrypt(bad)


def test_tampered_ciphertext_is_rejected() -> None:
    last = GOLDEN_TAGGED[-2:]
    tampered = GOLDEN_TAGGED[:-2] + ("00" if last != "00" else "ff")
    with pytest.raises(InvalidTag):
        ApiKeyRing(KEY_A).decrypt(tampered)


@pytest.mark.parametrize("bad", ["", "short", "z" * 64])
def test_current_key_must_be_64_hex_chars(bad: str) -> None:
    with pytest.raises(ValueError, match="ENCRYPTION_KEY must be a 64-character hex"):
        ApiKeyRing(bad)


@pytest.mark.parametrize("bad", ["short", "z" * 64])
def test_a_bad_previous_key_is_refused_not_ignored(bad: str) -> None:
    with pytest.raises(ValueError, match="ENCRYPTION_KEY_PREVIOUS must be a 64-character hex"):
        ApiKeyRing(KEY_A, previous=bad)


def test_previous_equal_to_current_is_harmless() -> None:
    ring = ApiKeyRing(KEY_A, previous=KEY_A)
    assert ring.decrypt(ring.encrypt(PLAINTEXT)) == PLAINTEXT
