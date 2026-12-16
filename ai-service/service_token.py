"""S8: verify per-request Ed25519 service tokens sent by the Next.js app.

The web app signs a short-lived JWT for every call (user id, role, method, path, one-time id).
This service holds only public keys, so it can verify but never mint one. Fail closed: any
problem raises ServiceTokenError and the caller answers 401.
"""

import base64
import binascii
import os
import threading
import time
from dataclasses import dataclass

import jwt
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey

from config import Settings

ROLES = frozenset({"user", "admin", "system"})
# S8 part 3: which routes each role may call. A leaked or misused token can only reach its own
# role's routes: user tokens (the signed-in client's own audit) never reach admin routes, admin
# tokens (minted by Next.js only after verifyAdmin) never act as a client, system tokens only
# the health probe. Prefixes match whole path segments. Anything not listed is denied.
_ROLE_PREFIXES: dict[str, tuple[str, ...]] = {
    "user": ("/questionnaire", "/report", "/assistant"),
    "admin": ("/admin", "/scraper", "/linkedin", "/newsletter", "/report/admin-regenerate"),
    "system": ("/scraper/health",),
}
_USER_DENIED = ("/report/admin-regenerate",)


def _under(path: str, prefix: str) -> bool:
    return path == prefix or path.startswith(prefix + "/")


def role_may_call(role: str, path: str) -> bool:
    if role == "user" and any(_under(path, p) for p in _USER_DENIED):
        return False
    return any(_under(path, p) for p in _ROLE_PREFIXES.get(role, ()))


_REQUIRED = ["sub", "role", "iss", "aud", "iat", "exp", "jti", "htm", "htp"]
_MAX_SEEN = 100_000


class ServiceTokenError(Exception):
    """The token is missing, malformed, expired, replayed or not bound to this request."""


@dataclass(frozen=True)
class ServiceClaims:
    sub: str
    role: str
    jti: str


_seen_jti: dict[str, float] = {}
_lock = threading.Lock()


def assert_single_worker(environ: dict[str, str] | os._Environ) -> None:
    """The one-time-id check keeps its memory inside this process. With several workers a
    captured token could be replayed once per worker, so refuse to start with more than one
    (uvicorn reads WEB_CONCURRENCY). To scale out, move `_seen_jti` to a shared store first."""
    raw = (environ.get("WEB_CONCURRENCY") or "").strip()
    if not raw:
        return
    try:
        workers = int(raw)
    except ValueError:
        raise RuntimeError(f"WEB_CONCURRENCY={raw!r} is not a number") from None
    if workers > 1:
        raise RuntimeError(
            f"WEB_CONCURRENCY={workers}: service-token replay protection is per process, "
            "so the AI service must run one worker until it uses a shared store."
        )


def _now() -> float:
    return time.time()


def parse_public_keys(raw: str) -> dict[str, Ed25519PublicKey]:
    keys: dict[str, Ed25519PublicKey] = {}
    for entry in filter(None, (e.strip() for e in raw.split(","))):
        kid, sep, b64 = entry.partition("=")
        try:
            if not sep or not kid:
                raise ValueError("expected kid=base64")
            keys[kid] = Ed25519PublicKey.from_public_bytes(base64.b64decode(b64, validate=True))
        except (ValueError, binascii.Error) as exc:
            raise ServiceTokenError("invalid SERVICE_TOKEN_PUBLIC_KEYS entry") from exc
    return keys


def _remember(jti: str, exp: float, now: float) -> None:
    """Record jti until it expires; a second use inside that window is a replay."""
    with _lock:
        for k in [k for k, e in _seen_jti.items() if e < now]:
            del _seen_jti[k]
        if jti in _seen_jti:
            raise ServiceTokenError("token already used")
        if len(_seen_jti) >= _MAX_SEEN:
            raise ServiceTokenError("replay cache full")
        _seen_jti[jti] = exp


def verify_service_token(token: str, method: str, path: str) -> ServiceClaims:
    cfg = Settings()
    keys = parse_public_keys(cfg.service_token_public_keys)
    if not keys:
        raise ServiceTokenError("token auth not configured")
    try:
        header = jwt.get_unverified_header(token)
        key = keys.get(header.get("kid", ""))
        if header.get("alg") != "EdDSA" or key is None:
            raise ServiceTokenError("unknown key or algorithm")
        claims = jwt.decode(
            token,
            key,
            algorithms=["EdDSA"],
            audience=cfg.service_token_audience,
            issuer=cfg.service_token_issuer,
            leeway=cfg.service_token_leeway_seconds,
            options={"require": _REQUIRED},
        )
    except jwt.PyJWTError as exc:
        raise ServiceTokenError("invalid token") from exc

    if not all(isinstance(claims[c], str) and claims[c] for c in ("sub", "jti", "htm", "htp")):
        raise ServiceTokenError("invalid claims")
    if claims["role"] not in ROLES:
        raise ServiceTokenError("unknown role")
    if claims["exp"] - claims["iat"] > cfg.service_token_max_ttl_seconds:
        raise ServiceTokenError("token lifetime too long")
    if claims["htm"] != method.upper() or claims["htp"] != path:
        raise ServiceTokenError("token not issued for this request")
    _remember(claims["jti"], float(claims["exp"]) + cfg.service_token_leeway_seconds, _now())
    return ServiceClaims(sub=claims["sub"], role=claims["role"], jti=claims["jti"])
