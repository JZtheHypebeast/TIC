"""RSS/Atom feed retrieval and parsing for articles pipeline."""

from __future__ import annotations

import logging
from dataclasses import dataclass
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from typing import Callable
from xml.etree import ElementTree

from app.core.http import fetch_feed, finish_feed_health, map_concurrently


@dataclass(frozen=True)
class FeedEntry:
    """Represents a parsed feed entry."""

    title: str
    url: str
    summary: str
    published: datetime | None
    feed: str


def fetch_entries(
    feeds: list[str],
    logger: logging.Logger,
    allow_network: bool,
    on_feed_progress: Callable[[int, int, str], None] | None = None,
    health: list[dict] | None = None,
) -> list[FeedEntry]:
    """Fetch and parse entries from feed URLs; per-feed status is appended to `health` when given."""
    if not allow_network:
        return []

    entries: list[FeedEntry] = []
    total = len(feeds)
    fetched = map_concurrently(lambda feed_url: fetch_feed(feed_url, user_agent="TIC-Articles/1.0"), feeds)
    for index, (feed_url, (xml_text, status)) in enumerate(zip(feeds, fetched), start=1):
        parsed = _parse_feed(xml_text, feed_url) if xml_text else []
        finish_feed_health(status, xml_text, len(parsed))
        if status["error"]:
            logger.warning("Articles: feed unavailable %s (%s)", feed_url, status["error"])
        if health is not None:
            health.append(status)
        entries.extend(parsed)
        if on_feed_progress is not None:
            on_feed_progress(index, total, feed_url)
    return entries


def _parse_feed(xml_text: str, feed_url: str) -> list[FeedEntry]:
    """Parse RSS or Atom feed XML text into entries."""
    try:
        root = ElementTree.fromstring(xml_text)
    except ElementTree.ParseError:
        return []

    channel = root.find("channel")
    if channel is not None:
        return _parse_rss(channel, feed_url)

    # In Atom the document root is itself <feed>.
    atom_feed = root if root.tag == "{http://www.w3.org/2005/Atom}feed" else root.find("{http://www.w3.org/2005/Atom}feed")
    if atom_feed is not None:
        return _parse_atom(atom_feed, feed_url)

    return []


def _parse_rss(channel: ElementTree.Element, feed_url: str) -> list[FeedEntry]:
    """Parse RSS channel items."""
    parsed: list[FeedEntry] = []
    for item in channel.findall("item"):
        title = _child_text(item, "title")
        link = _child_text(item, "link")
        summary = _child_text(item, "description")
        published = _parse_datetime(_child_text(item, "pubDate"))
        parsed.append(FeedEntry(title=title, url=link, summary=summary, published=published, feed=feed_url))
    return parsed


def _parse_atom(feed: ElementTree.Element, feed_url: str) -> list[FeedEntry]:
    """Parse Atom feed entries."""
    parsed: list[FeedEntry] = []
    ns = "{http://www.w3.org/2005/Atom}"
    for entry in feed.findall(f"{ns}entry"):
        title = (entry.findtext(f"{ns}title") or "").strip()
        summary = (entry.findtext(f"{ns}summary") or entry.findtext(f"{ns}content") or "").strip()
        # Prefer the original publication time; "updated" resurfaces edited old posts.
        published_raw = (entry.findtext(f"{ns}published") or entry.findtext(f"{ns}updated") or "").strip()
        link = ""
        for link_node in entry.findall(f"{ns}link"):
            href = link_node.attrib.get("href")
            if href:
                link = href.strip()
                break
        parsed.append(
            FeedEntry(
                title=title,
                url=link,
                summary=summary,
                published=_parse_datetime(published_raw),
                feed=feed_url,
            )
        )
    return parsed


def _child_text(parent: ElementTree.Element, tag: str) -> str:
    """Return direct child text by tag name."""
    return (parent.findtext(tag) or "").strip()


def _parse_datetime(value: str) -> datetime | None:
    """Parse datetime value from RSS/Atom fields."""
    if not value:
        return None

    try:
        parsed = parsedate_to_datetime(value)
        if parsed.tzinfo is None:
            parsed = parsed.replace(tzinfo=timezone.utc)
        return parsed.astimezone(timezone.utc)
    except (TypeError, ValueError, IndexError):
        # Fall through to ISO8601 parsing path below.
        pass

    try:
        text = value.replace("Z", "+00:00")
        parsed = datetime.fromisoformat(text)
        if parsed.tzinfo is None:
            parsed = parsed.replace(tzinfo=timezone.utc)
        return parsed.astimezone(timezone.utc)
    except ValueError:
        return None
