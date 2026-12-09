"""S7: the shared SSRF validator. Each address form must be refused with a logged reason."""

import logging

import pytest

from scraper import url_guard
from scraper.url_guard import BlockedURLError, article_link_allowed, check_url, resolve_public
from tests.ssrf_fixtures import FAKE_PUBLIC_IP, fake_resolver

BLOCKED_ADDRESSES = [
    # IPv4 special ranges
    ("127.0.0.1", "loopback"),
    ("127.8.9.10", "loopback"),
    ("10.1.2.3", "private"),
    ("172.16.0.1", "private"),
    ("172.18.0.5", "private"),  # Docker bridge network
    ("192.168.1.1", "private"),
    ("169.254.169.254", "link-local"),  # cloud metadata
    ("100.64.0.1", "cgnat"),
    ("100.127.255.254", "cgnat"),
    ("0.0.0.0", "unspecified"),  # noqa: S104 (test value, not a bind)
    ("224.0.0.1", "multicast"),
    ("239.255.255.250", "multicast"),
    ("240.0.0.1", "reserved"),
    ("255.255.255.255", "reserved"),
    ("0.1.2.3", "not-global"),  # "this network"
    ("192.0.2.1", "not-global"),  # documentation range
    ("198.18.0.1", "not-global"),  # benchmarking range
    # IPv6
    ("[::1]", "loopback"),
    ("[::]", "unspecified"),
    ("[fe80::1]", "link-local"),
    ("[fc00::1]", "private"),
    ("[fd12:3456::1]", "private"),
    ("[ff02::1]", "multicast"),
    ("[2001:db8::1]", "not-global"),
    # IPv4 embedded in IPv6
    ("[::ffff:127.0.0.1]", "ipv4-mapped:loopback"),
    ("[::ffff:169.254.169.254]", "ipv4-mapped:link-local"),
    ("[::ffff:a9fe:a9fe]", "ipv4-mapped:link-local"),
    ("[64:ff9b::a9fe:a9fe]", "nat64:link-local"),
    ("[64:ff9b::7f00:1]", "nat64:loopback"),
    ("[2002:7f00:1::]", "6to4"),
    ("[2001:0:4136:e378:8000:63bf:3fff:fdd2]", "teredo"),
]


@pytest.mark.parametrize(("host", "reason"), BLOCKED_ADDRESSES)
def test_internal_ip_literals_are_blocked(host: str, reason: str, caplog) -> None:
    with (
        caplog.at_level(logging.WARNING, logger="scraper.url_guard"),
        pytest.raises(BlockedURLError) as exc,
    ):
        check_url(f"http://{host}/latest/meta-data/")
    assert exc.value.reason == reason
    assert f"reason={reason}" in caplog.text


@pytest.mark.parametrize(
    "host",
    [
        "2130706433",  # decimal 127.0.0.1
        "0177.0.0.1",  # octal
        "0x7f.0.0.1",  # hex
        "0x7f000001",
        "127.1",  # short form
        "0x7f.1",
        "017700000001",
        "2852039166",  # decimal 169.254.169.254
        "0251.0376.0251.0376",
        "01.02.03.04",  # leading zeros
        "foo.123",  # numeric last label: browsers parse it as IPv4
    ],
)
def test_non_canonical_ip_forms_are_blocked(host: str, caplog) -> None:
    with (
        caplog.at_level(logging.WARNING, logger="scraper.url_guard"),
        pytest.raises(BlockedURLError) as exc,
    ):
        check_url(f"http://{host}/")
    assert exc.value.reason == "non-canonical-ip"
    assert "reason=non-canonical-ip" in caplog.text


@pytest.mark.parametrize(
    ("url", "reason"),
    [
        ("http://localhost/", "localhost"),
        ("http://LOCALHOST/", "localhost"),
        ("http://localhost./", "localhost"),
        ("http://api.localhost/", "localhost"),
        ("http://127.0.0.1./", "loopback"),
        ("http://postgres:5432/", "single-label"),  # Docker service names
        ("http://nextjs/", "single-label"),
        ("http://fastapi:8000/health", "single-label"),
        ("file:///etc/passwd", "scheme"),
        ("ftp://example.com/x", "scheme"),
        ("javascript:alert(1)", "scheme"),
        ("gopher://example.com/", "scheme"),
        ("data:text/html,hi", "scheme"),
        ("ws://example.com/", "scheme"),
        ("http://user:pw@example.com/", "userinfo"),
        ("http://example.com:8080/", "port"),
        ("http://example.com:22/", "port"),
        ("http://[fe80::1%25eth0]/", "bad-host"),
        ("http://exa mple.com/", "bad-host"),
        ("http:///nohost", "bad-host"),
    ],
)
def test_names_schemes_and_ports_are_blocked(url: str, reason: str, caplog) -> None:
    with (
        caplog.at_level(logging.WARNING, logger="scraper.url_guard"),
        pytest.raises(BlockedURLError) as exc,
    ):
        check_url(url)
    assert exc.value.reason == reason
    assert f"reason={reason}" in caplog.text


@pytest.mark.parametrize(
    ("url", "expected"),
    [
        ("https://www.securityweek.com/feed/", ("www.securityweek.com", 443)),
        ("http://feeds.feedburner.com/x", ("feeds.feedburner.com", 80)),
        ("HTTPS://WWW.Example.COM/Path?q=1", ("www.example.com", 443)),
        ("https://example.com:443/", ("example.com", 443)),
        ("http://93.184.215.14/", ("93.184.215.14", 80)),
        ("https://[2606:4700:4700::1111]/", ("2606:4700:4700::1111", 443)),
        ("https://[64:ff9b::808:808]/", ("64:ff9b::808:808", 443)),  # NAT64 of a public IP
    ],
)
def test_public_urls_pass(url: str, expected: tuple[str, int]) -> None:
    assert check_url(url) == expected


def test_block_log_names_host_but_not_path_or_query(caplog) -> None:
    with (
        caplog.at_level(logging.WARNING, logger="scraper.url_guard"),
        pytest.raises(BlockedURLError),
    ):
        check_url("http://127.0.0.1/private/path?token=SECRET123")
    assert "127.0.0.1" in caplog.text
    assert "SECRET123" not in caplog.text
    assert "/private/path" not in caplog.text


class TestResolution:
    async def test_name_resolving_to_private_ip_is_blocked(self, monkeypatch, caplog) -> None:
        monkeypatch.setattr(
            url_guard, "_getaddrinfo", fake_resolver(set(), {"db.internal.test": "172.18.0.5"})
        )
        with (
            caplog.at_level(logging.WARNING, logger="scraper.url_guard"),
            pytest.raises(BlockedURLError) as exc,
        ):
            await resolve_public("db.internal.test", 443)
        assert exc.value.reason == "private"
        assert "reason=private" in caplog.text

    async def test_metadata_name_is_blocked(self, monkeypatch) -> None:
        monkeypatch.setattr(
            url_guard,
            "_getaddrinfo",
            fake_resolver(set(), {"metadata.google.internal": "169.254.169.254"}),
        )
        with pytest.raises(BlockedURLError) as exc:
            await resolve_public("metadata.google.internal", 80)
        assert exc.value.reason == "link-local"

    async def test_any_private_address_in_the_answer_blocks(self, monkeypatch) -> None:
        async def mixed(host: str, port: int) -> list[str]:
            return [FAKE_PUBLIC_IP, "10.0.0.7"]

        monkeypatch.setattr(url_guard, "_getaddrinfo", mixed)
        with pytest.raises(BlockedURLError) as exc:
            await resolve_public("mixed.example.com", 443)
        assert exc.value.reason == "private"

    async def test_public_answer_returns_the_checked_address(self, monkeypatch) -> None:
        monkeypatch.setattr(url_guard, "_getaddrinfo", fake_resolver({"news.example.com"}))
        assert await resolve_public("news.example.com", 443) == FAKE_PUBLIC_IP

    async def test_host_checks_run_before_dns(self, monkeypatch) -> None:
        async def never(host: str, port: int) -> list[str]:
            raise AssertionError("DNS must not be queried for a blocked name")

        monkeypatch.setattr(url_guard, "_getaddrinfo", never)
        for host in ("localhost", "postgres", "2130706433", "127.0.0.1"):
            with pytest.raises(BlockedURLError):
                await resolve_public(host, 80)

    async def test_port_is_checked(self, monkeypatch) -> None:
        monkeypatch.setattr(url_guard, "_getaddrinfo", fake_resolver({"news.example.com"}))
        with pytest.raises(BlockedURLError) as exc:
            await resolve_public("news.example.com", 5432)
        assert exc.value.reason == "port"


class TestArticleLinks:
    @pytest.mark.parametrize(
        "url",
        [
            "file:///etc/passwd",
            "http://169.254.169.254/latest/meta-data/",
            "javascript:alert(1)",
            "http://localhost/admin",
            "http://postgres:5432/",
            "",
        ],
    )
    def test_unsafe_links_are_refused(self, url: str) -> None:
        assert article_link_allowed(url) is False

    def test_normal_link_is_kept(self) -> None:
        assert article_link_allowed("https://www.thehindu.com/news/national/article1.ece")


class TestPipelineDropsUnsafeLinks:
    async def test_unsafe_article_links_are_dropped_and_logged(self, caplog) -> None:
        from tests.test_untrusted import _article, _run_with

        text = "CCTV failed at the warehouse gate during a burglary."
        articles = [
            _article(text, url="file:///etc/passwd"),
            _article(text + " 2", url="http://169.254.169.254/latest/meta-data/"),
            _article(text + " 3", url="javascript:alert(1)"),
            _article(text + " 4", url="https://news.example.com/ok"),
        ]
        with caplog.at_level(logging.WARNING):
            stats = await _run_with(articles)

        assert stats["stored"] == 1
        assert stats["rejected_untrusted"] == 3
        assert caplog.text.count("dropped article with unsafe link") == 3
