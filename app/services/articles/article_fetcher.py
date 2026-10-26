"""Article page fetcher for article enrichment."""

from __future__ import annotations

import logging

from app.core.http import fetch_text


def fetch_page(url: str, logger: logging.Logger, timeout: int = 15) -> str:
    """Fetch a URL and return text/HTML body, empty string on errors."""
    if not url:
        return ""
    body, error = fetch_text(url, user_agent="TIC-Articles/1.0", timeout=timeout)
    if error:
        logger.debug("Article fetch failed url=%s err=%s", url, error)
    return body
