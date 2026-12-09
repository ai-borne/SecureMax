"""S7: the one SSRF validator for every scraper fetch (RSS and Playwright).

A destination is allowed only if it is http(s) on port 80/443 and every
address its name resolves to is public. Callers connect to the address that
`resolve_public` returned, so a second DNS answer (rebinding) is never used.
Every refusal is logged with the host and reason only: no path or query.
"""

import asyncio
import ipaddress
import logging
import re
import socket
from urllib.parse import urlsplit

logger = logging.getLogger(__name__)

ALLOWED_SCHEMES = {"http": 80, "https": 443}
ALLOWED_PORTS = frozenset(ALLOWED_SCHEMES.values())

_IP = ipaddress.IPv4Address | ipaddress.IPv6Address
_HOST_RE = re.compile(r"^[a-z0-9_]([a-z0-9_-]*[a-z0-9_])?(\.[a-z0-9_]([a-z0-9_-]*[a-z0-9_])?)*$")
# A last label that browsers/inet_aton read as a number makes the host an IPv4 form.
_NUMERIC_LABEL_RE = re.compile(r"^(0x[0-9a-f]*|[0-9]+)$")
_CGNAT = ipaddress.ip_network("100.64.0.0/10")
_PRIVATE = [
    ipaddress.ip_network(n) for n in ("10.0.0.0/8", "172.16.0.0/12", "192.168.0.0/16", "fc00::/7")
]
_NAT64 = [ipaddress.ip_network(n) for n in ("64:ff9b::/96", "64:ff9b:1::/48")]


class BlockedURLError(Exception):
    """A scraper destination that is not a public http(s) address."""

    def __init__(self, host: str | None, reason: str) -> None:
        super().__init__(f"blocked destination {host!r}: {reason}")
        self.host = host
        self.reason = reason


def block(host: str | None, reason: str) -> BlockedURLError:
    shown = (host or "")[:100]
    logger.warning("S7 blocked scraper destination: host=%r reason=%s", shown, reason)
    return BlockedURLError(host, reason)


def _ip_reason(ip: _IP) -> str | None:
    """Why this address is not public, or None if it is."""
    if isinstance(ip, ipaddress.IPv6Address):
        embedded, label = None, ""
        if ip.ipv4_mapped is not None:
            embedded, label = ip.ipv4_mapped, "ipv4-mapped"
        elif any(ip in net for net in _NAT64):
            embedded, label = ipaddress.IPv4Address(int(ip) & 0xFFFFFFFF), "nat64"
        elif ip.sixtofour is not None:
            return "6to4"
        elif ip.teredo is not None:
            return "teredo"
        if embedded is not None:
            inner = _ip_reason(embedded)
            return f"{label}:{inner}" if inner else None
    checks = (
        ("unspecified", ip.is_unspecified),
        ("loopback", ip.is_loopback),
        ("link-local", ip.is_link_local),
        ("multicast", ip.is_multicast),
        ("cgnat", ip in _CGNAT),
        ("private", any(ip in net for net in _PRIVATE)),
        ("reserved", ip.is_reserved),
        ("not-global", not ip.is_global),
    )
    return next((reason for reason, hit in checks if hit), None)


def _literal_ip(host: str) -> _IP | None:
    try:
        return ipaddress.ip_address(host)
    except ValueError:
        return None


def check_host(host: str | None, port: int) -> str:
    """Validate a host and port without DNS. Returns the normalised host."""
    if not host or "%" in host:
        raise block(host, "bad-host")
    host = host.lower()
    if host.endswith("."):
        host = host[:-1]
    ip = _literal_ip(host)
    if ip is not None:
        reason = _ip_reason(ip)
        if reason:
            raise block(host, reason)
    else:
        try:
            ascii_host = host.encode("idna").decode("ascii")
        except UnicodeError:
            raise block(host, "bad-host") from None
        if not _HOST_RE.match(ascii_host):
            raise block(host, "bad-host")
        labels = ascii_host.split(".")
        if _NUMERIC_LABEL_RE.match(labels[-1]):
            raise block(host, "non-canonical-ip")
        if labels[-1] == "localhost":
            raise block(host, "localhost")
        if len(labels) == 1:
            raise block(host, "single-label")
        host = ascii_host
    if port not in ALLOWED_PORTS:
        raise block(host, "port")
    return host


def check_url(url: str) -> tuple[str, int]:
    """Validate a URL without DNS. Returns (host, port)."""
    try:
        parts = urlsplit(url.strip())
        scheme = parts.scheme.lower()
        hostname = parts.hostname
        port = parts.port
    except ValueError:
        raise block(None, "bad-url") from None
    if scheme not in ALLOWED_SCHEMES:
        raise block(hostname, "scheme")
    if parts.username is not None or parts.password is not None:
        raise block(hostname, "userinfo")
    if " " in parts.netloc:
        raise block(hostname, "bad-host")
    host = check_host(hostname, port if port is not None else ALLOWED_SCHEMES[scheme])
    return host, port if port is not None else ALLOWED_SCHEMES[scheme]


async def _getaddrinfo(host: str, port: int) -> list[str]:
    infos = await asyncio.get_running_loop().getaddrinfo(host, port, type=socket.SOCK_STREAM)
    return list(dict.fromkeys(str(info[4][0]) for info in infos))


async def resolve_public(host: str, port: int) -> str:
    """Check the host, resolve it once, require every answer to be public.

    Returns the address to connect to. Callers must connect to it directly.
    """
    host = check_host(host, port)
    if _literal_ip(host) is not None:
        return host
    addresses = await _getaddrinfo(host, port)
    if not addresses:
        raise OSError(f"no addresses for {host}")
    for address in addresses:
        ip = _literal_ip(address.split("%", 1)[0])
        reason = _ip_reason(ip) if ip is not None else "bad-address"
        if reason:
            raise block(host, reason)
    return addresses[0]


def article_link_allowed(url: str) -> bool:
    """Stored article links must be public http(s) URLs (never fetched, but shown)."""
    try:
        check_url(url)
    except BlockedURLError:
        return False
    return True
