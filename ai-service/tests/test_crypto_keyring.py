"""S5: key ring. Ciphertext names its key, so keys can be rotated.

Wire formats (new): text  `k<8 hex key id>:<legacy base64>`
                    bytes `\\x00SMXK` + 4-byte key id + legacy nonce+ciphertext
Legacy (untagged) ciphertext must keep decrypting, with the current key or the previous one.
"""

import pytest
from cryptography.exceptions import InvalidTag

import crypto
from crypto import KeyRing, decrypt, decrypt_bytes, derive_key, encrypt, encrypt_bytes, key_id

OLD = "old-key-material-for-tests"
NEW = "new-key-material-for-tests"


class TestKeyId:
    def test_is_short_stable_and_not_the_key(self) -> None:
        kid = key_id(OLD)
        assert kid == key_id(OLD)
        assert len(kid) == 8
        assert all(c in "0123456789abcdef" for c in kid)
        assert OLD not in kid

    def test_differs_per_key(self) -> None:
        assert key_id(OLD) != key_id(NEW)


class TestText:
    def test_new_ciphertext_names_the_current_key(self) -> None:
        token = KeyRing(NEW).encrypt("answer")
        assert token.startswith(f"k{key_id(NEW)}:")
        assert KeyRing(NEW).decrypt(token) == "answer"

    def test_module_functions_accept_a_ring(self) -> None:
        ring = KeyRing(NEW)
        assert decrypt(encrypt("x", ring), ring) == "x"

    def test_module_functions_still_accept_a_raw_key_and_stay_untagged(self) -> None:
        raw = derive_key(OLD)
        token = encrypt("x", raw)
        # Untagged means "not in the `k<8 hex>:` form". A bare startswith("k") check is wrong:
        # the token is base64 of a random nonce, so about 1 in 64 start with "k" by chance.
        assert crypto._TEXT_TAG.match(token) is None
        assert decrypt(token, raw) == "x"

    def test_untagged_stays_untagged_even_when_the_nonce_makes_it_start_with_k(
        self, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        # First nonce byte 0x90 encodes to base64 "k": the case that made the test above flaky.
        monkeypatch.setattr(crypto.os, "urandom", lambda n: b"\x90" * n)
        raw = derive_key(OLD)
        token = encrypt("x", raw)
        assert token.startswith("k")
        assert crypto._TEXT_TAG.match(token) is None
        assert KeyRing(OLD).decrypt(token) == "x"

    def test_legacy_untagged_decrypts_with_the_current_key(self) -> None:
        legacy = encrypt("old answer", derive_key(OLD))
        assert KeyRing(OLD).decrypt(legacy) == "old answer"

    def test_legacy_untagged_decrypts_with_the_previous_key_during_rotation(self) -> None:
        legacy = encrypt("old answer", derive_key(OLD))
        assert KeyRing(NEW, previous=OLD).decrypt(legacy) == "old answer"

    def test_legacy_untagged_fails_loudly_once_its_key_is_gone(self) -> None:
        legacy = encrypt("old answer", derive_key(OLD))
        with pytest.raises(ValueError, match="any configured key"):
            KeyRing(NEW).decrypt(legacy)

    def test_tagged_with_previous_key_decrypts_during_rotation(self) -> None:
        token = KeyRing(OLD).encrypt("a")
        assert KeyRing(NEW, previous=OLD).decrypt(token) == "a"

    def test_tagged_with_a_retired_key_fails_loudly_and_names_only_the_id(self) -> None:
        token = KeyRing(OLD).encrypt("a")
        with pytest.raises(ValueError, match=key_id(OLD)) as exc:
            KeyRing(NEW).decrypt(token)
        assert OLD not in str(exc.value)

    def test_tampered_ciphertext_is_rejected(self) -> None:
        token = KeyRing(NEW).encrypt("a")
        body = token[:-4] + ("AAAA" if not token.endswith("AAAA") else "BBBB")
        with pytest.raises((InvalidTag, ValueError)):
            KeyRing(NEW).decrypt(body)

    def test_is_current(self) -> None:
        ring = KeyRing(NEW, previous=OLD)
        assert ring.is_current(KeyRing(NEW).encrypt("a")) is True
        assert ring.is_current(KeyRing(OLD).encrypt("a")) is False
        assert ring.is_current(encrypt("a", derive_key(OLD))) is False  # legacy untagged

    def test_previous_equal_to_current_is_ignored(self) -> None:
        ring = KeyRing(NEW, previous=NEW)
        assert ring.decrypt(ring.encrypt("a")) == "a"

    def test_blank_current_key_is_refused(self) -> None:
        with pytest.raises(ValueError, match="ENCRYPTION_KEY"):
            KeyRing("")


class TestBytes:
    def test_new_ciphertext_names_the_current_key(self) -> None:
        data = KeyRing(NEW).encrypt_bytes(b"%PDF-1.7 body")
        assert data.startswith(b"\x00SMXK" + bytes.fromhex(key_id(NEW)))
        assert KeyRing(NEW).decrypt_bytes(data) == b"%PDF-1.7 body"

    def test_module_functions_accept_a_ring(self) -> None:
        ring = KeyRing(NEW)
        assert decrypt_bytes(encrypt_bytes(b"x", ring), ring) == b"x"

    def test_legacy_untagged_decrypts_with_current_or_previous(self) -> None:
        legacy = encrypt_bytes(b"pdf", derive_key(OLD))
        assert KeyRing(OLD).decrypt_bytes(legacy) == b"pdf"
        assert KeyRing(NEW, previous=OLD).decrypt_bytes(legacy) == b"pdf"

    def test_legacy_untagged_fails_loudly_once_its_key_is_gone(self) -> None:
        legacy = encrypt_bytes(b"pdf", derive_key(OLD))
        with pytest.raises(ValueError, match="any configured key"):
            KeyRing(NEW).decrypt_bytes(legacy)

    def test_tagged_previous_key_decrypts_and_retired_key_fails(self) -> None:
        data = KeyRing(OLD).encrypt_bytes(b"pdf")
        assert KeyRing(NEW, previous=OLD).decrypt_bytes(data) == b"pdf"
        with pytest.raises(ValueError, match=key_id(OLD)):
            KeyRing(NEW).decrypt_bytes(data)

    def test_legacy_nonce_that_looks_like_a_header_still_decrypts(self, monkeypatch) -> None:
        """A random legacy nonce can start with magic + a configured key id (2^-72): the
        tagged attempt fails authentication, and the legacy attempt must still run."""
        fake_nonce = b"\x00SMXK" + bytes.fromhex(key_id(OLD)) + b"\x01\x02\x03"  # 12 bytes
        monkeypatch.setattr(crypto.os, "urandom", lambda n: fake_nonce[:n])
        legacy = encrypt_bytes(b"%PDF-1.7 a realistic body", derive_key(OLD))
        monkeypatch.undo()
        ring = KeyRing(OLD)
        assert ring._tagged_id(legacy) == key_id(OLD), "test must hit the tagged-looking path"
        assert ring.decrypt_bytes(legacy) == b"%PDF-1.7 a realistic body"

    def test_tampered_ciphertext_is_rejected(self) -> None:
        data = bytearray(KeyRing(NEW).encrypt_bytes(b"pdf"))
        data[-1] ^= 1
        with pytest.raises((InvalidTag, ValueError)):
            KeyRing(NEW).decrypt_bytes(bytes(data))

    def test_is_current_bytes(self) -> None:
        ring = KeyRing(NEW, previous=OLD)
        assert ring.is_current_bytes(KeyRing(NEW).encrypt_bytes(b"x")) is True
        assert ring.is_current_bytes(KeyRing(OLD).encrypt_bytes(b"x")) is False
        assert ring.is_current_bytes(encrypt_bytes(b"x", derive_key(OLD))) is False


def test_app_modules_build_their_ring_from_both_env_keys() -> None:
    """S5 wiring: ENCRYPTION_KEY is the current key, ENCRYPTION_KEY_PREVIOUS decrypts only.

    Subprocess, so importing the routers with these env values cannot disturb other tests.
    """
    import os
    import subprocess
    import sys

    code = (
        "import routers.questionnaire as q, routers.report as r, report.background as b\n"
        "from crypto import key_id\n"
        "for m in (q, r, b):\n"
        "    ring = m._enc_key\n"
        "    assert ring.current_id == key_id('k-new'), m.__name__\n"
        "    assert key_id('k-old') in ring._keys, m.__name__\n"
        "    assert ring.is_current(ring.encrypt('x')), m.__name__\n"
        "print('ok')\n"
    )
    env = {**os.environ, "ENCRYPTION_KEY": "k-new", "ENCRYPTION_KEY_PREVIOUS": "k-old"}
    result = subprocess.run(  # noqa: S603 - fixed code string, our own interpreter
        [sys.executable, "-c", code], env=env, capture_output=True, text=True, timeout=60
    )
    assert result.returncode == 0, result.stderr
    assert result.stdout.strip() == "ok"
