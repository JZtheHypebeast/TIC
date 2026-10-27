"""RSS CVE discovery helpers for organizational awareness."""

from __future__ import annotations

import logging
import re
from xml.etree import ElementTree

from app.core.http import fetch_feed, finish_feed_health, map_concurrently


CVE_REGEX = re.compile(r"CVE-\d{4}-\d{4,7}", re.IGNORECASE)


def discover_cves_from_feeds(
    feeds: list[str],
    logger: logging.Logger,
    allow_network: bool,
    health: list[dict] | None = None,
) -> list[dict[str, str]]:
    """Extract CVE IDs from RSS/Atom feeds as potential discovery hints; per-feed status goes to `health`."""
    if not allow_network:
        return []

    hits: list[dict[str, str]] = []
    fetched = map_concurrently(lambda feed_url: fetch_feed(feed_url, user_agent="TIC-OrgAwareness/1.0"), feeds)
    for feed_url, (xml_text, status) in zip(feeds, fetched):
        items: list[ElementTree.Element] = []
        if xml_text:
            try:
                root = ElementTree.fromstring(xml_text)
                items = [node for node in root.iter() if node.tag.split("}")[-1] in ("item", "entry")]
            except ElementTree.ParseError:
                logger.debug("RSS parse failed for %s", feed_url)
        finish_feed_health(status, xml_text, len(items))
        if status["error"]:
            logger.warning("OrgAwareness: feed unavailable %s (%s)", feed_url, status["error"])
        if health is not None:
            health.append(status)

        for item in items:
            title = _child_text(item, "title")
            description = _child_text(item, "description") or _child_text(item, "summary")
            link = _child_text(item, "link") or _atom_link(item)
            combined = f"{title} {description}"
            for match in CVE_REGEX.findall(combined):
                hits.append({"cve": match.upper(), "link": link or feed_url})

    return hits


def _child_text(parent: ElementTree.Element, tag: str) -> str:
    """Return text value of a child element by local tag name."""
    for child in list(parent):
        child_tag = child.tag.split("}")[-1]
        if child_tag == tag:
            return (child.text or "").strip()
    return ""


def _atom_link(parent: ElementTree.Element) -> str:
    for child in list(parent):
        if child.tag.split("}")[-1] == "link" and child.attrib.get("href"):
            return child.attrib["href"].strip()
    return ""
