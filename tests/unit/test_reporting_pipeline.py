"""Unit tests for reporting service."""

from __future__ import annotations

import logging
import tempfile
import unittest
from datetime import datetime, timedelta
from pathlib import Path

from app.pipelines.articles import run as run_articles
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
            org_run = repository.create_run_dir("organizational_awareness").run_dir
            art_run = repository.create_run_dir("articles").run_dir
            geo_run = repository.create_run_dir("geofeed").run_dir
            repository.write_json(
                org_run / "organizational_awareness.json",
                {
                    "category": "organizational_awareness",
                    "generated_at": "n/a",
                    "summary": {},
                    "items": [
                        {"vulnerability": {"known_exploited": True}},
                        {"vulnerability": {"known_exploited": False}},
                    ],
                },
            )
            repository.write_json(
                art_run / "articles.json",
                {
                    "category": "articles",
                    "generated_at": "n/a",
                    "summary": {},
                    "items": [
                        {"priority": "high", "iocs": [{"value": "1.1.1.1"}]},
                        {"priority": "low", "iocs": []},
                    ],
                },
            )
            repository.write_json(
                geo_run / "geofeed.json",
                {
                    "category": "geofeed",
                    "generated_at": "n/a",
                    "summary": {},
                    "items": [{"risk_level": "high", "decision": "action required"}],
                },
            )

            reporting = ReportingService(
                repository=repository,
                logger=logger,
                config={"reports": {"llm_executive_narrative_enabled": False}},
            )
            report = reporting.generate_executive_summary()
            markdown = report.artifacts["markdown"].read_text(encoding="utf-8")

            self.assertIn("## Aggregate Metrics", markdown)
            self.assertIn("Total items:", markdown)

    def test_generate_executive_summary_filters_by_lookback_days(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            repository = Repository(results_root=Path(tmp))
            logger = logging.getLogger("test")

            now = datetime.now()
            recent_date = now.strftime("%Y%m%d")
            recent_time = "120000"
            old_date = (now - timedelta(days=10)).strftime("%Y%m%d")
            old_time = "120000"

            recent_dir = repository.results_root / "articles" / recent_date / recent_time
            old_dir = repository.results_root / "articles" / old_date / old_time
            recent_dir.mkdir(parents=True, exist_ok=True)
            old_dir.mkdir(parents=True, exist_ok=True)

            repository.write_json(
                recent_dir / "articles.json",
                {
                    "category": "articles",
                    "generated_at": "recent",
                    "summary": {},
                    "items": [{"title": "recent entry"}],
                },
            )
            repository.write_json(
                old_dir / "articles.json",
                {
                    "category": "articles",
                    "generated_at": "old",
                    "summary": {},
                    "items": [{"title": "old entry"}],
                },
            )

            reporting = ReportingService(
                repository=repository,
                logger=logger,
                config={"reports": {"llm_executive_narrative_enabled": False}},
            )

            report_2d = reporting.generate_executive_summary(lookback_days=2)
            markdown_2d = report_2d.artifacts["markdown"].read_text(encoding="utf-8")
            self.assertIn("Window: last 2 day(s)", markdown_2d)
            self.assertIn("Total items: 1", markdown_2d)

            report_30d = reporting.generate_executive_summary(lookback_days=30)
            markdown_30d = report_30d.artifacts["markdown"].read_text(encoding="utf-8")
            self.assertIn("Window: last 30 day(s)", markdown_30d)
            self.assertIn("Total items: 2", markdown_30d)

    def test_executive_summary_category_overview_is_management_friendly(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            repository = Repository(results_root=Path(tmp))
            logger = logging.getLogger("test")
            run_dir = repository.create_run_dir("articles").run_dir
            repository.write_json(
                run_dir / "articles.json",
                {
                    "category": "articles",
                    "generated_at": "n/a",
                    "summary": {},
                    "items": [{"title": "entry"}],
                },
            )

            reporting = ReportingService(
                repository=repository,
                logger=logger,
                config={"reports": {"llm_executive_narrative_enabled": False}},
            )
            report = reporting.generate_executive_summary(lookback_days=7)
            markdown = report.artifacts["markdown"].read_text(encoding="utf-8")

            self.assertNotIn("summary={", markdown)
            self.assertIn("Articles:", markdown)

    def test_sanitize_exec_brief_removes_unsupported_claims(self) -> None:
        raw = {
            "executive_summary": "We observed an increase of 30% in our environment.",
            "risk_posture": "Risk increased significantly.",
            "key_highlights": ["122 unique IOC mentions were observed."],
            "recommended_actions": ["Increase monitoring immediately."],
        }
        cleaned = ReportingService._sanitize_exec_brief(raw)
        self.assertIsNotNone(cleaned)
        assert cleaned is not None
        self.assertNotIn("our environment", str(cleaned).lower())
        self.assertNotIn("unique ioc", str(cleaned).lower())
        self.assertNotIn("increase", str(cleaned.get("executive_summary", "")).lower())

    def test_top_threat_actors_are_rendered_in_executive_report(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            repository = Repository(results_root=Path(tmp))
            logger = logging.getLogger("test")
            run_dir = repository.create_run_dir("articles").run_dir
            repository.write_json(
                run_dir / "articles.json",
                {
                    "category": "articles",
                    "generated_at": "n/a",
                    "summary": {},
                    "items": [
                        {"title": "a", "threat_actors": [{"name": "Lazarus"}]},
                        {"title": "b", "threat_actors": [{"name": "Lazarus"}, {"name": "APT28"}]},
                        {"title": "c", "threat_actors": [{"name": "APT28"}]},
                    ],
                },
            )
            reporting = ReportingService(
                repository=repository,
                logger=logger,
                config={"reports": {"llm_executive_narrative_enabled": False}},
            )
            report = reporting.generate_executive_summary(lookback_days=7)
            markdown = report.artifacts["markdown"].read_text(encoding="utf-8")
            self.assertIn("## Top Threat Actors (Recent)", markdown)
            self.assertIn("Lazarus", markdown)
            self.assertIn("APT28", markdown)

    def test_generic_recommendations_are_replaced_with_actionable_fallback(self) -> None:
        metrics = {
            "known_exploited_cves": 8,
            "article_ioc_count": 122,
            "high_priority_or_risk": 84,
            "geofeed_action_required": 0,
            "top_threat_actors": [{"name": "Lazarus", "count": 5}],
        }
        brief = {"recommended_actions": ["Review security controls", "Consider improvements"]}
        out = ReportingService._ensure_actionable_recommendations(brief, metrics)
        self.assertIsNotNone(out)
        assert out is not None
        actions = out.get("recommended_actions", [])
        self.assertTrue(isinstance(actions, list) and len(actions) >= 3)
        joined = " ".join(actions).lower()
        self.assertIn("owner", joined)
        self.assertTrue(any(token in joined for token in ("within 24h", "within 48h", "within 7 days")))


if __name__ == "__main__":
    unittest.main()
