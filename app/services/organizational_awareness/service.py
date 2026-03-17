"""Facade service for organizational awareness pipeline collection."""

from __future__ import annotations

import logging
from typing import Any

from app.services.organizational_awareness.orchestrator import collect as collect_org_awareness


CATEGORY = "organizational_awareness"


def collect(config: dict[str, Any], logger: logging.Logger | None = None) -> dict[str, Any]:
    """Collect organizational awareness intelligence records."""
    active_logger = logger or logging.getLogger("tic")
    return collect_org_awareness(config=config, logger=active_logger)
