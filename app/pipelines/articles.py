"""Pipeline orchestration for articles."""

from __future__ import annotations

import logging
from typing import Any

from app.pipelines.common import run_pipeline
from app.reporting.builders.articles_pdf import build_pdf
from app.reporting.builders.pdf_layout import organization_name, report_marking
from app.services.articles.service import CATEGORY, collect
from app.services.export.ioc_package import write_ioc_package
from app.storage.repository import Repository


def run(repository: Repository, logger: logging.Logger, config: dict[str, Any]) -> dict[str, Any]:
    """Run the articles pipeline."""
    result = run_pipeline(
        category=CATEGORY,
        collector=collect,
        pdf_builder=build_pdf,
        repository=repository,
        logger=logger,
        config=config,
    )
    artifacts = {name: str(path) for name, path in result.artifacts.items()}
    try:
        package = write_ioc_package(
            result.payload,
            result.run_info.run_dir,
            repository.results_root,
            organization=organization_name(config),
            marking=report_marking(config, CATEGORY),
        )
        artifacts["iocs"] = str(package)
    except Exception:
        # The run's report is already saved. Without a finished package the next run still offers these indicators for loading.
        logger.exception("Articles: indicator package failed run_dir=%s", result.run_info.run_dir)
    return {
        "category": result.category,
        "run_dir": str(result.run_info.run_dir),
        "artifacts": artifacts,
    }
