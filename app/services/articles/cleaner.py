"""Text cleaning helpers for article content."""

from __future__ import annotations

import html
import re
from urllib.parse import urljoin


BOILERPLATE_TERMS = [
    "cookies",
    "privacy",
    "terms",
    "subscribe",
    "advert",
    "all rights reserved",
]
_BOILERPLATE_MAX_WORDS = 12
TRAILING_SECTION_MARKERS = [
    "related articles",
    "recent news",
    "hot this week",
    "topics",
    "top stories this week",
    "popular this week",
    "trending news",
    "latest news",
    "featured resources",
    "you might also like",
    "recommended for you",
    "related posts",
    "related content",
    "related articles more from author",
    "more from author",
]


def strip_html(raw_html: str) -> str:
    """Convert HTML into rough plain text."""
    text = re.sub(r"<script[\s\S]*?</script>", " ", raw_html, flags=re.IGNORECASE)
    text = re.sub(r"<style[\s\S]*?</style>", " ", text, flags=re.IGNORECASE)
    # Indicator lists are often one <pre> or a run of <br>; each entry must stay on its own line.
    text = re.sub(r"(?i)</(p|div|li|br|h[1-6]|td|th|tr|table|pre)\s*>|<br\s*/?>", "\n", text)
    text = re.sub(r"<[^>]+>", " ", text)
    text = html.unescape(text)
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    return text


def dehyphenate(text: str) -> str:
    """Fix common line-break hyphenation artifacts."""
    return re.sub(r"(\w)-\s+(\w)", r"\1\2", text)


def clean_article_text(raw_html_or_text: str, min_words: int = 30) -> str:
    """Clean and normalize article text for lightweight downstream analysis."""
    primary = _extract_primary_html_segment(raw_html_or_text)
    text = strip_html(primary)
    text = dehyphenate(text)

    lines: list[str] = []
    for raw_line in text.split("\n"):
        line = raw_line.strip()
        if not line:
            continue
        low = line.lower()
        # Only short lines are page furniture; "steals session cookies" in a sentence is the story.
        if len(line.split()) <= _BOILERPLATE_MAX_WORDS and any(term in low for term in BOILERPLATE_TERMS):
            continue
        lines.append(line)

    cleaned = "\n".join(lines)
    cleaned = _truncate_trailing_sections(cleaned)
    word_count = len(cleaned.split())
    if word_count < min_words:
        return ""
    return cleaned


def find_article_links(raw_html: str, base_url: str) -> list[str]:
    """Absolute http(s) links inside the article body (not the page chrome), in order of appearance."""
    links: list[str] = []
    for match in re.finditer(r"""(?is)<a\b[^>]*\bhref\s*=\s*["']([^"'#]+)["']""", _extract_primary_html_segment(raw_html or "")):
        url = urljoin(base_url, html.unescape(match.group(1).strip()))
        if url.startswith(("http://", "https://")) and url not in links:
            links.append(url)
    return links


def _extract_primary_html_segment(raw_html_or_text: str) -> str:
    """Best-effort extraction of the main article block from full HTML pages."""
    text = raw_html_or_text or ""
    lowered = text.lower()
    if "<html" not in lowered and "<body" not in lowered:
        return text

    # Pages often carry several <article> blocks (sidebar promos, related posts); the story is the
    # one with the most visible text, not necessarily the first.
    candidates = [match.group(1) for match in re.finditer(r"(?is)<article\b[^>]*>(.*?)</article>", text)]
    candidates += [match.group(1) for match in re.finditer(r"(?is)<main\b[^>]*>(.*?)</main>", text)]
    candidates += _content_divs(text)
    if not candidates:
        return text
    best = max(candidates, key=_visible_word_count)
    body_match = re.search(r"(?is)<body\b[^>]*>(.*)</body>", text)
    body = body_match.group(1) if body_match else text
    best_words = _visible_word_count(best)
    if best_words < 120 and _visible_word_count(body) > 3 * max(best_words, 1):
        return body  # the story lives outside every recognised container
    return best


_CONTENT_DIV_RE = re.compile(
    r"""(?is)<div\b[^>]*\bclass\s*=\s*["'][^"']*(?:entry-content|post-content|article-content|article-body|articlebody|post-body|story-body|single-content)[^"']*["'][^>]*>"""
)
_DIV_TAG_RE = re.compile(r"(?i)<(/?)div\b[^>]*>")


def _content_divs(text: str, limit: int = 6) -> list[str]:
    """Inner HTML of common CMS article-body containers, matched with balanced <div> nesting."""
    blocks: list[str] = []
    for opening in _CONTENT_DIV_RE.finditer(text):
        depth = 1
        for tag in _DIV_TAG_RE.finditer(text, opening.end()):
            depth += -1 if tag.group(1) else 1
            if depth == 0:
                blocks.append(text[opening.end() : tag.start()])
                break
        if len(blocks) >= limit:
            break
    return blocks


def _visible_word_count(html_segment: str) -> int:
    """Approximate number of readable words in an HTML fragment."""
    without_code = re.sub(r"(?is)<(script|style|noscript|svg)\b.*?</\1>", " ", html_segment)
    return len(re.sub(r"<[^>]+>", " ", without_code).split())


def _truncate_trailing_sections(text: str) -> str:
    """Cut navigation/sidebar sections that pollute scoring and IOC extraction.

    Only a marker that stands as its own heading line in the back part of the text counts; the same
    word in a menu near the top ("Topics") or inside a sentence must not cut the story.
    """
    minimum_offset = int(len(text) * 0.3)
    offset = 0
    for line in text.split("\n"):
        heading = re.sub(r"^\W+", "", line.strip().lower()).rstrip(":")
        if offset >= minimum_offset and heading in TRAILING_SECTION_MARKERS:
            return text[:offset].strip()
        offset += len(line) + 1
    return text
