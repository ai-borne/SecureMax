"""
Service authentication middleware for FastAPI.
Protects all endpoints except /health from unauthorized external access.
The Next.js app sends a short-lived Ed25519-signed token (service_token.py); its signed
subject becomes the only user id downstream code sees, and its role limits which routes
it can reach. The shared X-Service-Key is accepted only with ALLOW_INSECURE_LOCAL=true
(local development and tests).

Fail-closed by default: without a valid token every non-public request is rejected.

Environment variables are read at request time (not import time) so that
test fixtures can override them.
"""

import hmac
import logging
import os
from collections.abc import Awaitable, Callable

from fastapi import Request
from fastapi.responses import JSONResponse, Response
from starlette.middleware.base import BaseHTTPMiddleware

from service_token import ServiceTokenError, role_may_call, verify_service_token

logger = logging.getLogger(__name__)

PUBLIC_PATHS = {"/health"}


def _allow_insecure() -> bool:
    """Check ALLOW_INSECURE_LOCAL from .env via pydantic, with os.environ fallback."""
    try:
        from config import get_settings

        return get_settings().allow_insecure_local
    except Exception:
        return os.environ.get("ALLOW_INSECURE_LOCAL", "").lower() == "true"


def _bind_identity(request: Request, user_id: str) -> None:
    """Make the token's subject the only user id downstream code can see.

    Routes and get_user_db read the X-User-Id header, so replace whatever the caller sent.
    Removed in S8 part 3 once the routes read request.state directly.
    """
    headers = [(k, v) for k, v in request.scope["headers"] if k.lower() != b"x-user-id"]
    headers.append((b"x-user-id", user_id.encode()))
    request.scope["headers"] = headers
    request.state.user_id = user_id


class ServiceAuthMiddleware(BaseHTTPMiddleware):
    async def dispatch(
        self,
        request: Request,
        call_next: Callable[[Request], Awaitable[Response]],
    ) -> Response:
        if request.url.path in PUBLIC_PATHS:
            return await call_next(request)

        auth = request.headers.get("Authorization", "")
        if auth:
            # S8: a presented token is final. A bad one never falls back to the shared key.
            scheme, _, token = auth.partition(" ")
            try:
                if scheme.lower() != "bearer":
                    raise ServiceTokenError("not a bearer token")
                claims = verify_service_token(token.strip(), request.method, request.url.path)
            except ServiceTokenError as exc:
                logger.warning("service token rejected: %s path=%s", exc, request.url.path)
                return JSONResponse(status_code=401, content={"detail": "Invalid service token"})
            if not role_may_call(claims.role, request.url.path):
                logger.warning(
                    "service token role %s not allowed on %s", claims.role, request.url.path
                )
                return JSONResponse(status_code=403, content={"detail": "Role not allowed here"})
            _bind_identity(request, claims.sub if claims.role != "system" else "")
            request.state.role = claims.role
            return await call_next(request)

        if not _allow_insecure():
            # S8 part 3: outside local development a signed token is the only way in.
            return JSONResponse(status_code=401, content={"detail": "Service token required"})

        # Local development and tests only (ALLOW_INSECURE_LOCAL=true): the shared key.
        service_key = os.environ.get("AI_SERVICE_KEY", "")

        if not service_key:
            if _allow_insecure():
                return await call_next(request)
            return JSONResponse(
                status_code=403,
                content={"detail": "Service key not configured"},
            )

        provided_key = request.headers.get("X-Service-Key", "")
        if not hmac.compare_digest(provided_key, service_key):
            return JSONResponse(
                status_code=403,
                content={"detail": "Invalid or missing service key"},
            )

        return await call_next(request)
