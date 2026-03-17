"""Facade service for articles pipeline collection."""

from __future__ import annotations

import logging
from pathlib import Path
from typing import Any

from app.storage.repository import Repository

from app.services.articles.orchestrator import CATEGORY, collect as collect_articles


def collect(
    config: dict[str, Any],
    logger: logging.Logger | None = None,
    run_dir: Path | None = None,
    repository: Repository | None = None,
) -> dict[str, Any]:
    """Collect article intelligence records."""
    active_logger = logger or logging.getLogger("tic")
    return collect_articles(config=config, logger=active_logger, run_dir=run_dir, repository=repository)
