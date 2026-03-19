"""Text cleaning helpers for article content."""

from __future__ import annotations

import html
import re


BOILERPLATE_TERMS = [
    "cookies",
    "privacy",
    "terms",
    "subscribe",
    "advert",
    "all rights reserved",
]
TRAILING_SECTION_MARKERS = [
    "related articles",
    "recent news",
    "hot this week",
    "topics",
]


def strip_html(raw_html: str) -> str:
    """Convert HTML into rough plain text."""
    text = re.sub(r"(?i)</(p|div|li|br|h[1-6]|td|th|tr|table)\s*>", "\n", raw_html)
    text = re.sub(r"<script[\s\S]*?</script>", " ", text, flags=re.IGNORECASE)
    text = re.sub(r"<style[\s\S]*?</style>", " ", text, flags=re.IGNORECASE)
    text = re.sub(r"<[^>]+>", " ", text)
    text = html.unescape(text)
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    return text


def dehyphenate(text: str) -> str:
    """Fix common line-break hyphenation artifacts."""
    return re.sub(r"(\w)-\s+(\w)", r"\1\2", text)


def clean_article_text(raw_html_or_text: str, min_words: int = 30) -> str:
    """Clean and normalize article text for lightweight downstream analysis."""
    text = strip_html(raw_html_or_text)
    text = dehyphenate(text)

    lines: list[str] = []
    for raw_line in text.split("\n"):
        line = raw_line.strip()
        if not line:
            continue
        low = line.lower()
        if any(term in low for term in BOILERPLATE_TERMS):
            continue
        lines.append(line)

    cleaned = "\n".join(lines)
    cleaned = _truncate_trailing_sections(cleaned)
    word_count = len(cleaned.split())
    if word_count < min_words:
        return ""
    return cleaned


def _truncate_trailing_sections(text: str) -> str:
    """Cut navigation/sidebar sections that pollute scoring and IOC extraction."""
    lowered = text.lower()
    cut_points = [lowered.find(marker) for marker in TRAILING_SECTION_MARKERS if lowered.find(marker) != -1]
    if not cut_points:
        return text
    cut_at = min(cut_points)
    if cut_at <= 0:
        return text
    return text[:cut_at].strip()
