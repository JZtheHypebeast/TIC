"""Article page fetcher for article enrichment."""

from __future__ import annotations

import logging
from urllib.request import Request, urlopen


def fetch_page(url: str, logger: logging.Logger, timeout: int = 15) -> str:
    """Fetch a URL and return text/HTML body, empty string on errors."""
    if not url:
        return ""

    request = Request(url, headers={"User-Agent": "TIC-Articles/1.0"})
    try:
        with urlopen(request, timeout=timeout) as response:
            raw = response.read().decode("utf-8", errors="replace")
            return raw
    except OSError as exc:
        logger.debug("Article fetch failed url=%s err=%s", url, exc)
        return ""
