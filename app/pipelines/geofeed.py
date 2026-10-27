"""Pipeline orchestration for geofeed."""

from __future__ import annotations

import logging
from typing import Any

from app.pipelines.common import run_pipeline
from app.reporting.builders.geofeed_pdf import build_pdf
from app.services.geofeed.service import CATEGORY, collect
from app.storage.repository import Repository


def run(repository: Repository, logger: logging.Logger, config: dict[str, Any]) -> dict[str, Any]:
    """Run the geofeed pipeline."""
    result = run_pipeline(
        category=CATEGORY,
        collector=collect,
        pdf_builder=build_pdf,
        repository=repository,
        logger=logger,
        config=config,
    )
    return {
        "category": result.category,
        "run_dir": str(result.run_info.run_dir),
        "artifacts": {name: str(path) for name, path in result.artifacts.items()},
    }
