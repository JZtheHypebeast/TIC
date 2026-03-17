"""Unit tests for reporting service."""

from __future__ import annotations

import logging
import tempfile
import unittest
from pathlib import Path

from app.pipelines.articles import run as run_articles
from app.pipelines.geofeed import run as run_geofeed
from app.pipelines.organizational_awareness import run as run_org
from app.reporting.service import ReportingService
from app.storage.repository import Repository


class ReportingServiceTest(unittest.TestCase):
    """Validates report generation from latest category outputs."""

    def test_generate_category_report_writes_markdown_and_pdf(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            repository = Repository(results_root=Path(tmp))
            logger = logging.getLogger("test")
            run_articles(repository, logger, {})

            reporting = ReportingService(repository=repository, logger=logger)
            report = reporting.generate_category_report("articles")

            self.assertTrue(report.artifacts["markdown"].exists())
            self.assertTrue(report.artifacts["pdf"].exists())

    def test_generate_executive_summary_contains_aggregate_metrics(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            repository = Repository(results_root=Path(tmp))
            logger = logging.getLogger("test")
            run_org(repository, logger, {})
            run_articles(repository, logger, {})
            run_geofeed(repository, logger, {})

            reporting = ReportingService(repository=repository, logger=logger, config={})
            report = reporting.generate_executive_summary()
            markdown = report.artifacts["markdown"].read_text(encoding="utf-8")

            self.assertIn("## Aggregate Metrics", markdown)
            self.assertIn("Total items:", markdown)


if __name__ == "__main__":
    unittest.main()
