"""Small HTTP helpers for organizational awareness external sources."""

from __future__ import annotations

import json
import logging
from typing import Any
from urllib.parse import urlencode

from app.core.http import fetch_text


DEFAULT_USER_AGENT = "TIC-OrgAwareness/1.0"


def get_json(url: str, logger: logging.Logger, *, params: dict[str, Any] | None = None, timeout: int = 20) -> dict[str, Any]:
    """Fetch JSON from a URL and return an empty dict on failure."""
    request_url = f"{url}?{urlencode(params)}" if params else url
    body, error = fetch_text(request_url, user_agent=DEFAULT_USER_AGENT, timeout=timeout)
    if error:
        logger.debug("HTTP JSON fetch failed url=%s err=%s", request_url, error)
        return {}
    try:
        data = json.loads(body)
    except json.JSONDecodeError as exc:
        logger.debug("HTTP JSON decode failed url=%s err=%s", request_url, exc)
        return {}
    return data if isinstance(data, dict) else {}


def get_text(url: str, logger: logging.Logger, *, timeout: int = 20) -> str:
    """Fetch plain text from a URL and return empty string on failure."""
    body, error = fetch_text(url, user_agent=DEFAULT_USER_AGENT, timeout=timeout)
    if error:
        logger.debug("HTTP text fetch failed url=%s err=%s", url, error)
    return body
