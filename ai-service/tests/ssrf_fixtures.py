"""S7 test helpers: a local hostile server and a fake public address.

Everything stays on 127.0.0.1. The scraper must refuse loopback, so tests
pretend `*.public.test` resolves to FAKE_PUBLIC_IP (a global address) and
remap only the final TCP connect for that address to the local server.
Nothing else is remapped: an internal address in a redirect, page or feed
still points at the real loopback interface, and the server records every
request that reaches it.
"""

import socket
import threading
from collections.abc import Callable
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

FAKE_PUBLIC_IP = "93.184.215.14"
PUBLIC_HOST = "feed.public.test"
PRIVATE_NAME = "db.internal.test"  # Docker-style name that resolves to a private IP
PRIVATE_IP = "172.18.0.5"

Route = Callable[["HostileServer"], tuple[int, dict[str, str], str | bytes]]


class HostileServer:
    """HTTP server on 127.0.0.1 plus a raw TCP (WebSocket) and a UDP (STUN) listener."""

    def __init__(self) -> None:
        self.hits: list[str] = []
        self.routes: dict[str, Route] = {}
        server = self

        class Handler(BaseHTTPRequestHandler):
            def log_message(self, *args) -> None:  # keep test output quiet
                pass

            def _serve(self) -> None:
                server.hits.append(self.path)
                route = server.routes.get(self.path)
                status, headers, body = route(server) if route else (404, {}, "")
                data = body if isinstance(body, bytes) else body.encode()
                self.send_response(status)
                headers = {"Content-Type": "text/html", **headers}
                for k, v in headers.items():
                    self.send_header(k, v)
                self.send_header("Content-Length", str(len(data)))
                self.end_headers()
                self.wfile.write(data)

            do_GET = _serve  # noqa: N815 (stdlib handler name)
            do_POST = _serve  # noqa: N815

        self._http = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        self.port = self._http.server_port
        self.ws_connects = 0
        self._tcp = socket.socket()
        self._tcp.bind(("127.0.0.1", 0))
        self._tcp.listen(8)
        self.ws_port = self._tcp.getsockname()[1]
        self.udp_packets = 0
        self._udp = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self._udp.bind(("127.0.0.1", 0))
        self._udp.settimeout(0.2)
        self.udp_port = self._udp.getsockname()[1]

    @property
    def internal(self) -> str:
        """Base URL of the loopback server as an attacker would name it."""
        return f"http://127.0.0.1:{self.port}"

    def start(self) -> None:
        threading.Thread(target=self._http.serve_forever, daemon=True).start()
        threading.Thread(target=self._accept_tcp, daemon=True).start()
        threading.Thread(target=self._read_udp, daemon=True).start()

    def stop(self) -> None:
        self._http.shutdown()
        self._http.server_close()
        self._tcp.close()
        self._udp.close()

    def _accept_tcp(self) -> None:
        while True:
            try:
                conn, _ = self._tcp.accept()
            except OSError:
                return
            self.ws_connects += 1
            conn.close()

    def _read_udp(self) -> None:
        while True:
            try:
                self._udp.recvfrom(2048)
                self.udp_packets += 1
            except TimeoutError:
                continue
            except OSError:
                return


def fake_resolver(public_hosts: set[str], private: dict[str, str] | None = None):
    """Replacement for url_guard._getaddrinfo: no real DNS in tests."""
    private = private or {}

    async def _resolve(host: str, port: int) -> list[str]:
        if host in public_hosts:
            return [FAKE_PUBLIC_IP]
        if host in private:
            return [private[host]]
        raise OSError(f"test resolver: unknown host {host}")

    return _resolve


def remap_public(server: HostileServer, dialled: list[tuple[str, int]]):
    """Map (FAKE_PUBLIC_IP, 80|443) to the local server; record every dial."""

    def _target(host: str, port: int) -> tuple[str, int]:
        dialled.append((host, port))
        if host == FAKE_PUBLIC_IP:
            return "127.0.0.1", server.port
        return host, port

    return _target
