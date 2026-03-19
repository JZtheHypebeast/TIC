"""RSS/Atom ingestion for geofeed pipeline."""

from __future__ import annotations

import logging
from dataclasses import dataclass
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from typing import Callable
from xml.etree import ElementTree

from app.services.organizational_awareness.http_client import get_text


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
) -> list[GeoFeedEntry]:
    """Fetch geofeed entries from configured feeds."""
    if not allow_network:
        return []

    entries: list[GeoFeedEntry] = []
    total = len(feeds)
    for index, feed_url in enumerate(feeds, start=1):
        xml_text = get_text(feed_url, logger)
        if not xml_text:
            if on_feed_progress is not None:
                on_feed_progress(index, total, feed_url)
            continue
        parsed = _parse_feed(xml_text, feed_url)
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
            out.append(
                GeoFeedEntry(
                    title=(item.findtext("title") or "").strip(),
                    url=(item.findtext("link") or "").strip(),
                    summary=(item.findtext("description") or "").strip(),
                    published=_parse_datetime((item.findtext("pubDate") or "").strip()),
                    feed=feed_url,
                )
            )
        return out

    atom = root.find("{http://www.w3.org/2005/Atom}feed")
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
        out.append(
            GeoFeedEntry(
                title=(entry.findtext(f"{ns}title") or "").strip(),
                url=link,
                summary=(entry.findtext(f"{ns}summary") or entry.findtext(f"{ns}content") or "").strip(),
                published=_parse_datetime(
                    (entry.findtext(f"{ns}updated") or entry.findtext(f"{ns}published") or "").strip()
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
