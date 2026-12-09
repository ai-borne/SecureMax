"""S7: an httpx client that can only reach public addresses.

The network backend resolves each host once through `url_guard.resolve_public`
and connects to that exact address (TLS still uses the hostname for SNI and
certificate checks), so DNS rebinding cannot swap in an internal address.
Redirects are followed here, one hop at a time, each hop validated.

S25: the body is streamed and capped (counted after decompression, so a gzip bomb
is stopped too), and one deadline covers every hop plus the body, so a hostile or
broken source cannot exhaust memory or hold a run open.
"""

import asyncio
from urllib.parse import urljoin

import httpx
from httpcore import AsyncNetworkBackend, AsyncNetworkStream
from httpcore._backends.auto import AutoBackend

from scraper.url_guard import block, check_url, resolve_public

MAX_REDIRECTS = 5
MAX_BODY_BYTES = 5 * 1024 * 1024  # real feeds are well under 2 MiB
FETCH_BUDGET_SECONDS = 60
_REBUILT_HEADERS = {"content-encoding", "content-length", "transfer-encoding"}


class ResponseTooLargeError(Exception):
    """A response body that exceeds MAX_BODY_BYTES."""


class PinnedBackend(AsyncNetworkBackend):
    """Connects only to the public address `resolve_public` checked."""

    def __init__(self) -> None:
        self._inner = AutoBackend()

    async def connect_tcp(
        self,
        host: str,
        port: int,
        timeout: float | None = None,
        local_address: str | None = None,
        socket_options=None,
    ) -> AsyncNetworkStream:
        address = await resolve_public(host, port)
        return await self._inner.connect_tcp(
            address,
            port,
            timeout=timeout,
            local_address=local_address,
            socket_options=socket_options,
        )

    async def connect_unix_socket(self, path: str, timeout=None, socket_options=None):
        raise block(path, "unix-socket")

    async def sleep(self, seconds: float) -> None:
        await self._inner.sleep(seconds)


def pinned_client(**kwargs) -> httpx.AsyncClient:
    """httpx client: pinned connects, no automatic redirects, no .netrc or env settings."""
    transport = httpx.AsyncHTTPTransport(retries=0)
    pool = transport._pool  # httpx has no public hook for the network backend
    if not hasattr(pool, "_network_backend"):
        raise RuntimeError("httpcore changed: cannot install the S7 pinned network backend")
    pool._network_backend = PinnedBackend()
    return httpx.AsyncClient(transport=transport, follow_redirects=False, trust_env=False, **kwargs)


async def _read_capped(response: httpx.Response) -> httpx.Response:
    """Read the (decoded) body up to MAX_BODY_BYTES; return it as a plain Response."""
    chunks: list[bytes] = []
    total = 0
    async for chunk in response.aiter_bytes():
        total += len(chunk)
        if total > MAX_BODY_BYTES:
            raise ResponseTooLargeError(f"body over {MAX_BODY_BYTES} bytes")
        chunks.append(chunk)
    # The body is already decoded, so drop the headers that describe the wire form.
    headers = [
        (k, v) for k, v in response.headers.multi_items() if k.lower() not in _REBUILT_HEADERS
    ]
    return httpx.Response(
        response.status_code, headers=headers, content=b"".join(chunks), request=response.request
    )


async def safe_get(client: httpx.AsyncClient, url: str) -> httpx.Response:
    """GET with every redirect hop checked, the body capped and one overall deadline."""
    async with asyncio.timeout(FETCH_BUDGET_SECONDS):
        for _ in range(MAX_REDIRECTS + 1):
            check_url(url)
            response = await client.send(client.build_request("GET", url), stream=True)
            try:
                if not response.has_redirect_location:
                    return await _read_capped(response)
                url = urljoin(str(response.url), response.headers["location"])
            finally:
                await response.aclose()
    raise ConnectionError(f"more than {MAX_REDIRECTS} redirects")
