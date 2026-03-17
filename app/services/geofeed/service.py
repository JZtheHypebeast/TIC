"""Facade service for geofeed pipeline collection."""

from __future__ import annotations

import logging
from pathlib import Path
from typing import Any

from app.services.geofeed.orchestrator import CATEGORY, collect as collect_geofeed
from app.storage.repository import Repository


def collect(
    config: dict[str, Any],
    logger: logging.Logger | None = None,
    run_dir: Path | None = None,
    repository: Repository | None = None,
) -> dict[str, Any]:
    """Collect geofeed intelligence records."""
    active_logger = logger or logging.getLogger("tic")
    return collect_geofeed(config=config, logger=active_logger, run_dir=run_dir, repository=repository)
