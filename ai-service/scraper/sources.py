"""
Tiered source fetchers: News API (tier 1), RSS (tier 2), Playwright (tier 3).
Each fetcher returns a list of RawArticle instances.
"""

import asyncio
import html as _html_mod
import logging
import re
from datetime import datetime
from xml.etree.ElementTree import Element

import httpx
from defusedxml.ElementTree import fromstring as safe_fromstring

_TAG_RE = re.compile(r"<[^>]*>?")  # matches <tag> and truncated <tag (no closing >)
_WS_RE = re.compile(r"\s+")


def strip_html(text: str) -> str:
    """Remove HTML markup and decode entities, collapsing whitespace.

    Applied to all content fields before they enter RawArticle so no HTML
    ever reaches the DB summary column or Gemini prompt. The regex also
    handles truncated tags (e.g. '<h2 clas' cut off mid-attribute) that
    News API returns when content is trimmed at a fixed character limit.
    """
    text = _TAG_RE.sub(" ", text)
    text = _html_mod.unescape(text)
    return _WS_RE.sub(" ", text).strip()


from config import get_settings
from newsletter.constants import DOMAIN_KEYWORD_MAP
from scraper.browser_proxy import BrowserProxy
from scraper.models import RawArticle
from scraper.safe_http import pinned_client, safe_get
from scraper.url_guard import check_url

logger = logging.getLogger(__name__)

# SSOT: any term that maps to a CPP domain is security-relevant.
# Derived from DOMAIN_KEYWORD_MAP so the DB filter and the tagging pipeline
# always use the same vocabulary — no duplicate list to maintain.
SECURITY_KEYWORDS: list[str] = sorted(DOMAIN_KEYWORD_MAP.keys())


async def fetch_news_api(
    query: str = "physical security",
    page_size: int = 20,
) -> list[RawArticle]:
    """Tier 1: News API — most reliable source."""
    settings = get_settings()
    if not settings.news_api_key:
        return []

    url = "https://newsapi.org/v2/everything"
    params = {
        "q": query,
        "language": "en",
        "sortBy": "publishedAt",
        "pageSize": page_size,
        "apiKey": settings.news_api_key,
    }

    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.get(url, params=params)
        if resp.status_code != 200:
            raise ConnectionError(f"News API returned {resp.status_code}")

        data = resp.json()
        articles: list[RawArticle] = []
        for item in data.get("articles", []):
            raw = item.get("content") or item.get("description") or ""
            content = strip_html(raw)
            if not content:
                continue
            articles.append(
                RawArticle(
                    url=item["url"],
                    title=strip_html(item.get("title", "")),
                    content=content,
                    source_name=item.get("source", {}).get("name", "Unknown"),
                    source_tier="news_api",
                    published_at=_parse_datetime(item.get("publishedAt")),
                )
            )
        return articles


_RSS_HEADERS = {
    # Many CDN/WAF setups (Cloudflare, Akamai) block the default python-httpx UA.
    # A browser-like UA avoids 403 blocks while remaining honest about our identity.
    "User-Agent": (
        "Mozilla/5.0 (compatible; RaivanGlobalScraper/1.0; "
        "+https://raivanglobal.com/security-intel)"
    ),
}


async def fetch_rss_feed(feed_url: str, source_name: str) -> list[RawArticle]:
    """Tier 2: RSS feeds — stable, niche sources."""
    async with pinned_client(timeout=30, headers=_RSS_HEADERS) as client:  # S7
        resp = await safe_get(client, feed_url)
        if resp.status_code != 200:
            raise ConnectionError(f"RSS feed returned {resp.status_code}")

    root = safe_fromstring(resp.text)
    articles: list[RawArticle] = []

    for item in root.iter("item"):
        title = strip_html(_get_text(item, "title"))
        link = _get_text(item, "link")
        description = strip_html(_get_text(item, "description"))
        pub_date = _get_text(item, "pubDate")

        if not link or not description:
            continue

        combined = f"{title} {description}".lower()
        if not any(kw in combined for kw in SECURITY_KEYWORDS):
            continue

        articles.append(
            RawArticle(
                url=link,
                title=title,
                content=description,
                source_name=source_name,
                source_tier="rss",
                published_at=_parse_rss_date(pub_date),
            )
        )

    return articles


def _get_text(element: Element, tag: str) -> str:
    child = element.find(tag)
    return child.text.strip() if child is not None and child.text else ""


def _parse_datetime(dt_str: str | None) -> datetime | None:
    if not dt_str:
        return None
    try:
        return datetime.fromisoformat(dt_str.replace("Z", "+00:00"))
    except (ValueError, TypeError):
        return None


def _parse_rss_date(dt_str: str) -> datetime | None:
    if not dt_str:
        return None
    try:
        from email.utils import parsedate_to_datetime

        return parsedate_to_datetime(dt_str)
    except (ValueError, TypeError):
        return None


from scraper.source_loader import get_playwright_targets, get_rss_feeds

RSS_FEEDS = get_rss_feeds()

PLAYWRIGHT_TARGETS = get_playwright_targets()
TARGET_BUDGET_SECONDS = 60  # S25: wall-clock limit for scraping one Playwright target

# S7: WebRTC UDP bypasses the proxy; only the "force" variant of the flag stops it.
BROWSER_ARGS = ["--force-webrtc-ip-handling-policy=disable_non_proxied_udp"]


async def fetch_playwright_tier() -> list[RawArticle]:
    """Tier 3: Playwright — fragile, last resort for sites without RSS/API."""
    articles: list[RawArticle] = []
    try:
        from playwright.async_api import async_playwright
    except ImportError:
        logger.warning("Playwright not installed — skipping tier 3")
        return []

    try:
        # S7: all browser traffic goes through the validating proxy; no service workers.
        proxy = BrowserProxy()
        async with async_playwright() as p, proxy as proxy_url:
            browser = await p.chromium.launch(
                headless=True, proxy={"server": proxy_url}, args=BROWSER_ARGS
            )
            context = await browser.new_context(service_workers="block")
            for target in PLAYWRIGHT_TARGETS:
                proxy.new_target()  # S25: each target gets its own byte budget
                page = await context.new_page()
                try:
                    async with asyncio.timeout(TARGET_BUDGET_SECONDS):  # S25
                        check_url(target["url"])
                        await page.goto(
                            target["url"],
                            timeout=15000,
                            wait_until="domcontentloaded",
                        )
                        containers = await page.query_selector_all(target["selector_article"])
                        found_before = len(articles)
                        for el in containers[: target["max_articles"]]:
                            try:
                                title_el = await el.query_selector(target["selector_title"])
                                link_el = await el.query_selector(target["selector_link"])
                                if not title_el or not link_el:
                                    continue
                                title = (await title_el.inner_text() or "").strip()
                                href = await link_el.get_attribute("href") or ""
                                if not href:
                                    continue
                                if not href.startswith("http"):
                                    base = target["url"].rstrip("/")
                                    href = f"{base}/{href.lstrip('/')}"
                                # S2: inner_text skips hidden text; text_content keeps it
                                content = (await el.inner_text() or "").strip()
                                if title:
                                    articles.append(
                                        RawArticle(
                                            url=href,
                                            title=title,
                                            content=content[:500],
                                            source_name=target["name"],
                                            source_tier="playwright",
                                        )
                                    )
                            except Exception as e:
                                logger.debug(
                                    "Skipping element in %s: %s",
                                    target["name"],
                                    e,
                                )
                        if len(articles) == found_before:
                            # Rule 12: a silent empty target hides a dead page or stale selectors.
                            logger.warning(
                                "Playwright target %s yielded 0 articles "
                                "(selector_article matched %d containers)",
                                target["name"],
                                len(containers),
                            )
                except TimeoutError:
                    logger.warning(
                        "Playwright target %s exceeded its %ds time budget",
                        target["name"],
                        TARGET_BUDGET_SECONDS,
                    )
                except Exception as e:
                    logger.warning("Playwright failed for %s: %s", target["name"], e)
                finally:
                    await page.close()
            await browser.close()
    except Exception as e:
        logger.error("Playwright browser launch failed: %s", e)

    return articles
