"""Small HTTP helpers for organizational awareness external sources."""

from __future__ import annotations

import json
import logging
from typing import Any
from urllib.error import URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen


DEFAULT_USER_AGENT = "TIC-OrgAwareness/1.0"


def get_json(url: str, logger: logging.Logger, *, params: dict[str, Any] | None = None, timeout: int = 20) -> dict[str, Any]:
    """Fetch JSON from a URL and return an empty dict on failure."""
    request_url = f"{url}?{urlencode(params)}" if params else url
    request = Request(request_url, headers={"User-Agent": DEFAULT_USER_AGENT})
    try:
        with urlopen(request, timeout=timeout) as response:
            payload = response.read().decode("utf-8", errors="replace")
        data = json.loads(payload)
        return data if isinstance(data, dict) else {}
    except (URLError, OSError, json.JSONDecodeError) as exc:
        logger.debug("HTTP JSON fetch failed url=%s err=%s", request_url, exc)
        return {}


def get_text(url: str, logger: logging.Logger, *, timeout: int = 20) -> str:
    """Fetch plain text from a URL and return empty string on failure."""
    request = Request(url, headers={"User-Agent": DEFAULT_USER_AGENT})
    try:
        with urlopen(request, timeout=timeout) as response:
            return response.read().decode("utf-8", errors="replace")
    except (URLError, OSError) as exc:
        logger.debug("HTTP text fetch failed url=%s err=%s", url, exc)
        return ""
