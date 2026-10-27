"""RSS/Atom ingestion for geofeed pipeline."""

from __future__ import annotations

import logging
from dataclasses import dataclass
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
import html
import re
from typing import Callable
from xml.etree import ElementTree

from app.core.http import fetch_feed, finish_feed_health, map_concurrently


@dataclass(frozen=True)
class GeoFeedEntry:
    """Represents one geofeed entry candidate."""

    title: str
    url: str
    summary: str
    published: datetime | None
    feed: str


def fetch_entries(
    feeds: list[str],
    logger: logging.Logger,
    allow_network: bool,
    max_items_per_feed: int,
    on_feed_progress: Callable[[int, int, str], None] | None = None,
    health: list[dict] | None = None,
) -> list[GeoFeedEntry]:
    """Fetch geofeed entries from configured feeds; per-feed status is appended to `health` when given."""
    if not allow_network:
        return []

    entries: list[GeoFeedEntry] = []
    total = len(feeds)
    fetched = map_concurrently(lambda feed_url: fetch_feed(feed_url, user_agent="TIC-GeoFeed/1.0"), feeds)
    for index, (feed_url, (xml_text, status)) in enumerate(zip(feeds, fetched), start=1):
        parsed = _parse_feed(xml_text, feed_url) if xml_text else []
        finish_feed_health(status, xml_text, len(parsed))
        if status["error"]:
            logger.warning("GeoFeed: feed unavailable %s (%s)", feed_url, status["error"])
        if health is not None:
            health.append(status)
        entries.extend(parsed[:max_items_per_feed])
        if on_feed_progress is not None:
            on_feed_progress(index, total, feed_url)
    return entries


def _parse_feed(xml_text: str, feed_url: str) -> list[GeoFeedEntry]:
    """Parse RSS or Atom XML into geofeed entries."""
    try:
        root = ElementTree.fromstring(xml_text)
    except ElementTree.ParseError:
        return []

    channel = root.find("channel")
    if channel is not None:
        out: list[GeoFeedEntry] = []
        for item in channel.findall("item"):
            raw_summary = (item.findtext("description") or "").strip()
            out.append(
                GeoFeedEntry(
                    title=(item.findtext("title") or "").strip(),
                    url=(item.findtext("link") or "").strip(),
                    summary=_clean_summary_text(raw_summary),
                    published=_parse_datetime((item.findtext("pubDate") or "").strip()),
                    feed=feed_url,
                )
            )
        return out

    # In Atom the document root is itself <feed>.
    atom = root if root.tag == "{http://www.w3.org/2005/Atom}feed" else root.find("{http://www.w3.org/2005/Atom}feed")
    if atom is None:
        return []

    ns = "{http://www.w3.org/2005/Atom}"
    out: list[GeoFeedEntry] = []
    for entry in atom.findall(f"{ns}entry"):
        link = ""
        for link_node in entry.findall(f"{ns}link"):
            href = link_node.attrib.get("href")
            if href:
                link = href.strip()
                break
        raw_summary = (entry.findtext(f"{ns}summary") or entry.findtext(f"{ns}content") or "").strip()
        out.append(
            GeoFeedEntry(
                title=(entry.findtext(f"{ns}title") or "").strip(),
                url=link,
                summary=_clean_summary_text(raw_summary),
                published=_parse_datetime(
                    (entry.findtext(f"{ns}published") or entry.findtext(f"{ns}updated") or "").strip()
                ),
                feed=feed_url,
            )
        )
    return out


def _parse_datetime(value: str) -> datetime | None:
    """Parse publication timestamps from feed fields."""
    if not value:
        return None
    try:
        parsed = parsedate_to_datetime(value)
        if parsed.tzinfo is None:
            parsed = parsed.replace(tzinfo=timezone.utc)
        return parsed.astimezone(timezone.utc)
    except Exception:
        pass

    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
        if parsed.tzinfo is None:
            parsed = parsed.replace(tzinfo=timezone.utc)
        return parsed.astimezone(timezone.utc)
    except ValueError:
        return None


def _clean_summary_text(raw_html_or_text: str) -> str:
    """Normalize feed summary into plain text for downstream LLM/classifier use."""
    if not raw_html_or_text:
        return ""
    text = raw_html_or_text
    text = re.sub(r"(?i)</(p|div|li|br|h[1-6]|td|th|tr|table)\s*>", "\n", text)
    text = re.sub(r"<script[\s\S]*?</script>", " ", text, flags=re.IGNORECASE)
    text = re.sub(r"<style[\s\S]*?</style>", " ", text, flags=re.IGNORECASE)
    text = re.sub(r"<[^>]+>", " ", text)
    text = html.unescape(text)
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    text = re.sub(r"\s+", " ", text).strip()
    return text
