"""S8 part 1: Ed25519 per-request service tokens (verifier + middleware, dual-accept).

Every test must fail when its control is removed. The signer here mirrors what the
Next.js side will do in part 2 (same claims, same header layout).
"""

import base64
import time
import uuid

import jwt
import pytest
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from fastapi import FastAPI, Request
from fastapi.testclient import TestClient

import service_token
from auth_middleware import ServiceAuthMiddleware

KID = "k1"
ISS = "raivan-web"
AUD = "ai-service"


def _pub_b64(priv: Ed25519PrivateKey) -> str:
    raw = priv.public_key().public_bytes(serialization.Encoding.Raw, serialization.PublicFormat.Raw)
    return base64.b64encode(raw).decode()


def _sign(priv: Ed25519PrivateKey, **over) -> str:
    now = int(time.time())
    claims = {
        "iss": ISS,
        "aud": AUD,
        "sub": "user-A",
        "role": "user",
        "iat": now,
        "exp": now + 30,
        "jti": uuid.uuid4().hex,
        "htm": "GET",
        "htp": "/assistant/echo",
    }
    claims.update(over)
    headers = {"kid": KID}
    claims = {k: v for k, v in claims.items() if v is not None}
    return jwt.encode(claims, priv, algorithm="EdDSA", headers=headers)


@pytest.fixture
def priv(monkeypatch) -> Ed25519PrivateKey:
    key = Ed25519PrivateKey.generate()
    monkeypatch.setenv("SERVICE_TOKEN_PUBLIC_KEYS", f"{KID}={_pub_b64(key)}")
    monkeypatch.setenv("AI_SERVICE_KEY", "legacy-key")
    service_token._seen_jti.clear()
    return key


@pytest.fixture
def client() -> TestClient:
    app = FastAPI()
    app.add_middleware(ServiceAuthMiddleware)

    @app.get("/assistant/echo")
    async def echo(request: Request) -> dict:
        return {
            "user": request.headers.get("X-User-Id", ""),
            "role": getattr(request.state, "role", None),
        }

    @app.get("/scraper/health")
    async def scraper_health(request: Request) -> dict:
        return {
            "user": request.headers.get("X-User-Id", ""),
            "role": getattr(request.state, "role", None),
        }

    @app.get("/assistant/other")
    async def other() -> dict:
        return {"ok": True}

    return TestClient(app)


def _bearer(tok: str) -> dict:
    return {"Authorization": f"Bearer {tok}"}


def test_valid_token_sets_user_from_sub_not_from_header(priv, client):
    r = client.get("/assistant/echo", headers={**_bearer(_sign(priv)), "X-User-Id": "victim"})
    assert r.status_code == 200
    assert r.json() == {"user": "user-A", "role": "user"}


def test_forged_user_id_with_legacy_key_still_accepted_during_dual_accept(priv, client):
    # Documents phase 1 only; PR 3 removes the legacy path and flips this test.
    r = client.get(
        "/assistant/echo", headers={"X-Service-Key": "legacy-key", "X-User-Id": "victim"}
    )
    assert r.status_code == 200
    assert r.json()["user"] == "victim"


def test_bad_token_never_falls_back_to_legacy_key(priv, client):
    r = client.get(
        "/assistant/echo",
        headers={**_bearer("garbage"), "X-Service-Key": "legacy-key", "X-User-Id": "victim"},
    )
    assert r.status_code == 401


def test_expired_token_rejected(priv, client):
    past = int(time.time()) - 100
    tok = _sign(priv, iat=past - 30, exp=past)
    assert client.get("/assistant/echo", headers=_bearer(tok)).status_code == 401


def test_lifetime_over_max_rejected(priv, client):
    now = int(time.time())
    tok = _sign(priv, iat=now, exp=now + 3600)
    assert client.get("/assistant/echo", headers=_bearer(tok)).status_code == 401


def test_wrong_audience_rejected(priv, client):
    assert (
        client.get("/assistant/echo", headers=_bearer(_sign(priv, aud="other"))).status_code == 401
    )


def test_wrong_issuer_rejected(priv, client):
    assert (
        client.get("/assistant/echo", headers=_bearer(_sign(priv, iss="evil"))).status_code == 401
    )


def test_missing_required_claims_rejected(priv, client):
    for claim in ("sub", "jti", "exp", "iat", "htm", "htp", "role"):
        tok = _sign(priv, **{claim: None})
        assert client.get("/assistant/echo", headers=_bearer(tok)).status_code == 401, claim


def test_signed_by_unknown_key_rejected(priv, client):
    other = Ed25519PrivateKey.generate()
    assert client.get("/assistant/echo", headers=_bearer(_sign(other))).status_code == 401


def test_alg_none_rejected(priv, client):
    now = int(time.time())
    tok = jwt.encode(
        {
            "iss": ISS,
            "aud": AUD,
            "sub": "user-A",
            "role": "user",
            "iat": now,
            "exp": now + 30,
            "jti": "x1",
            "htm": "GET",
            "htp": "/assistant/echo",
        },
        None,
        algorithm="none",
        headers={"kid": KID},
    )
    assert client.get("/assistant/echo", headers=_bearer(tok)).status_code == 401


def test_hs256_signed_with_public_key_bytes_rejected(priv, client):
    # Algorithm-confusion attack: HMAC using the public key as the secret.
    now = int(time.time())
    secret = base64.b64decode(_pub_b64(priv))
    tok = jwt.encode(
        {
            "iss": ISS,
            "aud": AUD,
            "sub": "admin",
            "role": "admin",
            "iat": now,
            "exp": now + 30,
            "jti": "x2",
            "htm": "GET",
            "htp": "/assistant/echo",
        },
        secret,
        algorithm="HS256",
        headers={"kid": KID},
    )
    assert client.get("/assistant/echo", headers=_bearer(tok)).status_code == 401


def test_replayed_jti_rejected(priv, client):
    tok = _sign(priv)
    assert client.get("/assistant/echo", headers=_bearer(tok)).status_code == 200
    assert client.get("/assistant/echo", headers=_bearer(tok)).status_code == 401


def test_token_bound_to_path(priv, client):
    assert (
        client.get(
            "/assistant/other", headers=_bearer(_sign(priv, htp="/assistant/echo"))
        ).status_code
        == 401
    )


def test_token_bound_to_method(priv, client):
    assert client.post("/assistant/echo", headers=_bearer(_sign(priv, htm="GET"))).status_code in (
        401,
    )


def test_unknown_kid_rejected(priv, client, monkeypatch):
    monkeypatch.setenv("SERVICE_TOKEN_PUBLIC_KEYS", f"other={_pub_b64(priv)}")
    assert client.get("/assistant/echo", headers=_bearer(_sign(priv))).status_code == 401


def test_rotation_overlap_accepts_old_and_new_kid(priv, client, monkeypatch):
    new = Ed25519PrivateKey.generate()
    monkeypatch.setenv("SERVICE_TOKEN_PUBLIC_KEYS", f"{KID}={_pub_b64(priv)},k2={_pub_b64(new)}")
    tok_new = jwt.encode(
        {
            "iss": ISS,
            "aud": AUD,
            "sub": "user-B",
            "role": "user",
            "iat": int(time.time()),
            "exp": int(time.time()) + 30,
            "jti": "n1",
            "htm": "GET",
            "htp": "/assistant/echo",
        },
        new,
        algorithm="EdDSA",
        headers={"kid": "k2"},
    )
    assert client.get("/assistant/echo", headers=_bearer(tok_new)).json()["user"] == "user-B"
    assert client.get("/assistant/echo", headers=_bearer(_sign(priv))).json()["user"] == "user-A"


def test_token_with_no_keys_configured_rejected(priv, client, monkeypatch):
    monkeypatch.delenv("SERVICE_TOKEN_PUBLIC_KEYS")
    assert client.get("/assistant/echo", headers=_bearer(_sign(priv))).status_code == 401


def test_system_role_gets_no_tenant(priv, client):
    tok = _sign(priv, sub="system", role="system", htp="/scraper/health")
    r = client.get("/scraper/health", headers={**_bearer(tok), "X-User-Id": "victim"})
    assert r.json() == {"user": "", "role": "system"}


def test_unknown_role_rejected(priv, client):
    assert (
        client.get("/assistant/echo", headers=_bearer(_sign(priv, role="root"))).status_code == 401
    )


def test_token_not_accepted_in_x_service_key(priv, client):
    r = client.get("/assistant/echo", headers={"X-Service-Key": _sign(priv)})
    assert r.status_code == 403


# ── S8 part 3: tokens are mandatory outside local dev, and each role has its own routes ──


@pytest.fixture
def strict(monkeypatch):
    """Production-like: ALLOW_INSECURE_LOCAL off (conftest turns it on for the other suites)."""
    monkeypatch.setenv("ALLOW_INSECURE_LOCAL", "false")


@pytest.fixture
def open_client() -> TestClient:
    app = FastAPI()
    app.add_middleware(ServiceAuthMiddleware)

    @app.api_route("/{rest:path}", methods=["GET", "POST"])
    async def anything(rest: str, request: Request) -> dict:
        return {"user": request.headers.get("X-User-Id", "")}

    return TestClient(app)


def test_legacy_key_rejected_when_not_local_dev(priv, strict, open_client):
    r = open_client.get(
        "/assistant/x", headers={"X-Service-Key": "legacy-key", "X-User-Id": "victim"}
    )
    assert r.status_code == 401


def test_request_without_any_credentials_rejected_when_not_local_dev(priv, strict, open_client):
    assert open_client.get("/assistant/x").status_code == 401


def test_token_still_works_when_not_local_dev(priv, strict, open_client):
    r = open_client.get("/assistant/x", headers=_bearer(_sign(priv, htp="/assistant/x")))
    assert r.status_code == 200
    assert r.json()["user"] == "user-A"


def test_health_stays_public(priv, strict, open_client):
    assert open_client.get("/health").status_code == 200


ROUTES = [
    # (role, method, path, allowed)
    ("user", "POST", "/questionnaire/start", True),
    ("user", "GET", "/report/r1/full", True),
    ("user", "POST", "/assistant/ask", True),
    ("user", "POST", "/report/admin-regenerate", False),
    ("user", "POST", "/scraper/run", False),
    ("user", "GET", "/admin/cpp/stats", False),
    ("user", "POST", "/linkedin/draft", False),
    ("user", "POST", "/newsletter/draft", False),
    ("admin", "POST", "/scraper/run", True),
    ("admin", "GET", "/scraper/articles", True),
    ("admin", "POST", "/report/admin-regenerate", True),
    ("admin", "GET", "/admin/cpp/stats", True),
    ("admin", "POST", "/questionnaire/start", False),
    ("admin", "GET", "/report/r1/full", False),
    ("system", "GET", "/scraper/health", True),
    ("system", "POST", "/scraper/run", False),
    ("system", "POST", "/questionnaire/start", False),
    ("system", "GET", "/admin/cpp/stats", False),
    ("user", "GET", "/unknown/path", False),
    # a prefix match must stop at a path-segment boundary
    ("user", "GET", "/reports-evil/x", False),
]


@pytest.mark.parametrize(("role", "method", "path", "allowed"), ROUTES)
def test_role_route_policy(priv, strict, open_client, role, method, path, allowed):
    tok = _sign(priv, role=role, htm=method, htp=path)
    r = open_client.request(method, path, headers=_bearer(tok))
    assert r.status_code == (200 if allowed else 403), (role, method, path)


def test_production_refuses_to_start_without_token_public_keys(monkeypatch):
    from config import get_settings

    monkeypatch.setenv("ALLOW_INSECURE_LOCAL", "false")
    for name in ("DATABASE_URL", "ADMIN_DATABASE_URL", "GEMINI_API_KEY", "ENCRYPTION_KEY"):
        monkeypatch.setenv(name, "set")
    monkeypatch.delenv("SERVICE_TOKEN_PUBLIC_KEYS", raising=False)
    with pytest.raises(RuntimeError, match="SERVICE_TOKEN_PUBLIC_KEYS"):
        get_settings()


# ── The replay cache lives in one process, so more than one worker would weaken it ──


def test_multiple_workers_refused_while_replay_cache_is_per_process():
    with pytest.raises(RuntimeError, match="replay"):
        service_token.assert_single_worker({"WEB_CONCURRENCY": "4"})


@pytest.mark.parametrize("env", [{}, {"WEB_CONCURRENCY": "1"}, {"WEB_CONCURRENCY": ""}])
def test_single_worker_is_fine(env):
    service_token.assert_single_worker(env)


def test_garbage_worker_count_is_refused_not_ignored():
    with pytest.raises(RuntimeError):
        service_token.assert_single_worker({"WEB_CONCURRENCY": "lots"})


def test_no_deploy_file_asks_uvicorn_for_more_workers():
    from pathlib import Path

    root = Path(__file__).resolve().parents[2]
    for name in ("Dockerfile.backend", "docker-compose.yml", "docker-compose.prod.yml"):
        text = (root / name).read_text()
        assert "--workers" not in text, name
        assert "WEB_CONCURRENCY" not in text, name
