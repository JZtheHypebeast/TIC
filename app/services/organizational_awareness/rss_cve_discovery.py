"""RSS CVE discovery helpers for organizational awareness."""

from __future__ import annotations

import logging
import re
from xml.etree import ElementTree

from app.services.organizational_awareness.http_client import get_text


CVE_REGEX = re.compile(r"CVE-\d{4}-\d{4,7}", re.IGNORECASE)


def discover_cves_from_feeds(feeds: list[str], logger: logging.Logger, allow_network: bool) -> list[dict[str, str]]:
    """Extract CVE IDs from RSS feeds as potential discovery hints."""
    if not allow_network:
        return []

    hits: list[dict[str, str]] = []
    for feed_url in feeds:
        xml_text = get_text(feed_url, logger)
        if not xml_text:
            continue

        try:
            root = ElementTree.fromstring(xml_text)
        except ElementTree.ParseError:
            logger.debug("RSS parse failed for %s", feed_url)
            continue

        for item in root.findall(".//item"):
            title = _child_text(item, "title")
            description = _child_text(item, "description")
            link = _child_text(item, "link")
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
