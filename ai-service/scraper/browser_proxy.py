"""S7: local forward proxy that is Chromium's only way out during scraping.

Chromium sends every request (navigations, redirect hops, sub-resources,
page JavaScript, WebSockets) to this proxy with the hostname unresolved.
The proxy validates the destination with `url_guard`, resolves it once and
connects to that checked address, so redirects, sub-resources and DNS
rebinding cannot reach an internal address. One client connection is bound
to one validated destination.

S25: each scraped target gets a byte budget shared by all its connections. Once
it is spent, relays stop and new connections get 503 until `new_target()`.
"""

import asyncio
import contextlib
import logging
from asyncio import open_connection
from urllib.parse import urlsplit

from scraper.url_guard import BlockedURLError, check_url, resolve_public

logger = logging.getLogger(__name__)

_HEAD_LIMIT = 64 * 1024
_HEAD_TIMEOUT = 30
_HOP_HEADERS = {"proxy-connection", "proxy-authorization", "connection", "keep-alive"}
MAX_TARGET_BYTES = 50 * 1024 * 1024  # a news page plus its images/scripts is far smaller


class ByteBudget:
    """Bytes the proxy may relay (both directions, all connections) for one target."""

    def __init__(self, limit: int) -> None:
        self.limit = limit
        self.used = 0
        self.exceeded = False

    def charge(self, size: int) -> bool:
        """Count `size` bytes if they fit; once refused, everything stays refused."""
        if self.exceeded or self.used + size > self.limit:
            self.exceeded = True
            return False
        self.used += size
        return True

    def reset(self) -> None:
        self.used = 0
        self.exceeded = False


def _reply(writer: asyncio.StreamWriter, status: str) -> None:
    writer.write(f"HTTP/1.1 {status}\r\nContent-Length: 0\r\nConnection: close\r\n\r\n".encode())


async def _pipe(
    reader: asyncio.StreamReader, writer: asyncio.StreamWriter, budget: ByteBudget
) -> None:
    try:
        while data := await reader.read(65536):
            already = budget.exceeded
            if not budget.charge(len(data)):
                if not already:
                    logger.warning("S25 scraper proxy byte budget spent (%d bytes)", budget.limit)
                break
            writer.write(data)
            await writer.drain()
    except (ConnectionError, OSError):
        pass
    finally:
        writer.close()


def _destination(method: str, target: str) -> tuple[str, int, str | None]:
    """(host, port, origin-form path or None for CONNECT); raises BlockedURLError."""
    if method == "CONNECT":
        parts = urlsplit(f"//{target}")
        return parts.hostname or "", parts.port or 0, None  # checked by resolve_public
    host, port = check_url(target)
    parts = urlsplit(target)
    path = parts.path or "/"
    if parts.query:
        path += f"?{parts.query}"
    return host, port, path


async def _handle(
    reader: asyncio.StreamReader, writer: asyncio.StreamWriter, budget: ByteBudget
) -> None:
    upstream: asyncio.StreamWriter | None = None
    try:
        head = await asyncio.wait_for(reader.readuntil(b"\r\n\r\n"), _HEAD_TIMEOUT)
        request_line, *header_lines = head.decode("latin-1").split("\r\n")
        method, target, version = request_line.split(" ", 2)
        if budget.exceeded:
            _reply(writer, "503 Service Unavailable")
            return
        host, port, path = _destination(method, target)
        address = await resolve_public(host, port)
        up_reader, upstream = await open_connection(address, port)
        if path is None:
            writer.write(b"HTTP/1.1 200 Connection Established\r\n\r\n")
        else:
            headers = [
                h
                for h in header_lines
                if h and h.split(":", 1)[0].strip().lower() not in _HOP_HEADERS
            ]
            out = "\r\n".join([f"{method} {path} {version}", *headers, "Connection: close"])
            upstream.write(f"{out}\r\n\r\n".encode("latin-1"))
        await asyncio.gather(_pipe(reader, upstream, budget), _pipe(up_reader, writer, budget))
    except BlockedURLError:
        _reply(writer, "403 Forbidden")  # already logged by url_guard
    except (ValueError, asyncio.IncompleteReadError, asyncio.LimitOverrunError, TimeoutError):
        _reply(writer, "400 Bad Request")
    except OSError as e:
        logger.info("Scraper proxy could not reach upstream: %s", type(e).__name__)
        _reply(writer, "502 Bad Gateway")
    finally:
        if upstream is not None:
            upstream.close()
        with contextlib.suppress(Exception):
            await writer.drain()
        writer.close()


class BrowserProxy:
    """`async with BrowserProxy() as url:` gives the proxy URL for Playwright."""

    def __init__(self, max_bytes: int | None = None) -> None:
        self._server: asyncio.Server | None = None
        self._tasks: set[asyncio.Task] = set()
        self._budget = ByteBudget(MAX_TARGET_BYTES if max_bytes is None else max_bytes)

    def new_target(self) -> None:
        """Start a fresh byte budget; call before scraping each target."""
        self._budget.reset()

    async def _accept(self, reader: asyncio.StreamReader, writer: asyncio.StreamWriter) -> None:
        task = asyncio.current_task()
        if task is not None:
            self._tasks.add(task)
        try:
            await _handle(reader, writer, self._budget)
        finally:
            self._tasks.discard(task)

    async def __aenter__(self) -> str:
        self._server = await asyncio.start_server(self._accept, "127.0.0.1", 0, limit=_HEAD_LIMIT)
        port = self._server.sockets[0].getsockname()[1]
        return f"http://127.0.0.1:{port}"

    async def __aexit__(self, *exc) -> None:
        if self._server is not None:
            self._server.close()
        for task in list(self._tasks):
            task.cancel()
        await asyncio.gather(*self._tasks, return_exceptions=True)
        if self._server is not None:
            await self._server.wait_closed()
