"""Report generation orchestration."""

from __future__ import annotations

import logging
from typing import Callable

from app.models.results import ReportResult
from app.reporting.builders import (
    articles_builder,
    executive_summary_builder,
    geofeed_builder,
    organizational_awareness_builder,
)
from app.services.llm.client import LLMClient
from app.services.export.markdown_exporter import export_markdown
from app.services.export.pdf_exporter import export_pdf_placeholder
from app.storage.repository import Repository


BuilderFn = Callable[[dict], str]


class ReportingService:
    """Generates category and executive summary reports from stored results."""

    def __init__(self, repository: Repository, logger: logging.Logger, config: dict | None = None) -> None:
        self.repository = repository
        self.logger = logger
        self.config = config or {}

    def generate_category_report(self, category: str) -> ReportResult:
        """Generate a report for a single category using its latest result data."""
        latest = self.repository.latest_run_dir(category)
        if latest is None:
            payload = {
                "category": category,
                "generated_at": "n/a",
                "summary": {},
                "items": [],
            }
        else:
            payload_path = latest / f"{category}.json"
            payload = self.repository.read_json(payload_path) if payload_path.exists() else {
                "category": category,
                "generated_at": "n/a",
                "summary": {},
                "items": [],
            }

        builder = self._category_builder(category)
        markdown = builder(payload)
        return self._write_report_artifacts(report_name=category, markdown=markdown)

    def generate_executive_summary(self) -> ReportResult:
        """Generate executive summary from latest outputs across all categories."""
        category_payloads: dict[str, dict | None] = {}
        for category in ["organizational_awareness", "articles", "geofeed"]:
            latest = self.repository.latest_run_dir(category)
            if latest is None:
                category_payloads[category] = None
                continue

            payload_path = latest / f"{category}.json"
            category_payloads[category] = self.repository.read_json(payload_path) if payload_path.exists() else None

        metrics = self._compute_exec_metrics(category_payloads)
        narrative = self._generate_exec_narrative(category_payloads, metrics)
        markdown = executive_summary_builder.build_report(
            category_payloads,
            metrics=metrics,
            llm_narrative=narrative,
        )
        return self._write_report_artifacts(report_name="executive_summary", markdown=markdown)

    def _write_report_artifacts(self, report_name: str, markdown: str) -> ReportResult:
        run_info = self.repository.create_run_dir("reporting")
        md_path = export_markdown(self.repository, run_info.run_dir / f"{report_name}.md", markdown)
        pdf_path = export_pdf_placeholder(
            self.repository,
            run_info.run_dir / f"{report_name}.pdf",
            title=report_name,
            source_markdown=markdown,
        )

        self.logger.info("Report generated name=%s run_dir=%s", report_name, run_info.run_dir)
        return ReportResult(
            report_name=report_name,
            run_info=run_info,
            markdown=markdown,
            artifacts={"markdown": md_path, "pdf": pdf_path},
        )

    @staticmethod
    def _category_builder(category: str) -> BuilderFn:
        builders: dict[str, BuilderFn] = {
            "organizational_awareness": organizational_awareness_builder.build_report,
            "articles": articles_builder.build_report,
            "geofeed": geofeed_builder.build_report,
        }

        if category not in builders:
            raise ValueError(f"Unsupported category for report generation: {category}")

        return builders[category]

    @staticmethod
    def _compute_exec_metrics(category_payloads: dict[str, dict | None]) -> dict[str, int]:
        """Compute aggregate executive summary metrics across categories."""
        org_payload = category_payloads.get("organizational_awareness") or {}
        art_payload = category_payloads.get("articles") or {}
        geo_payload = category_payloads.get("geofeed") or {}

        org_items = org_payload.get("items", []) if isinstance(org_payload, dict) else []
        art_items = art_payload.get("items", []) if isinstance(art_payload, dict) else []
        geo_items = geo_payload.get("items", []) if isinstance(geo_payload, dict) else []
        if not isinstance(org_items, list):
            org_items = []
        if not isinstance(art_items, list):
            art_items = []
        if not isinstance(geo_items, list):
            geo_items = []

        known_exploited = sum(
            1
            for item in org_items
            if isinstance(item, dict) and bool(item.get("vulnerability", {}).get("known_exploited"))
        )
        article_iocs = sum(
            len(item.get("iocs", []))
            for item in art_items
            if isinstance(item, dict) and isinstance(item.get("iocs"), list)
        )
        high_priority_or_risk = sum(
            1
            for item in art_items
            if isinstance(item, dict) and str(item.get("priority", "")).lower() == "high"
        ) + sum(
            1
            for item in geo_items
            if isinstance(item, dict) and str(item.get("risk_level", "")).lower() == "high"
        )
        geofeed_action_required = sum(
            1
            for item in geo_items
            if isinstance(item, dict) and str(item.get("decision", "")).lower() == "action required"
        )

        return {
            "total_items": len(org_items) + len(art_items) + len(geo_items),
            "high_priority_or_risk": high_priority_or_risk,
            "known_exploited_cves": known_exploited,
            "article_ioc_count": article_iocs,
            "geofeed_action_required": geofeed_action_required,
        }

    def _generate_exec_narrative(
        self,
        category_payloads: dict[str, dict | None],
        metrics: dict[str, int],
    ) -> str | None:
        """Optionally generate LLM executive narrative text from summary metrics."""
        reporting_cfg = self.config.get("reports", {}) if isinstance(self.config, dict) else {}
        if not bool(reporting_cfg.get("llm_executive_narrative_enabled", False)):
            return None

        llm_cfg = self.config.get("llm", {}) if isinstance(self.config, dict) else {}
        client = LLMClient(
            provider=str(llm_cfg.get("provider", "stub")),
            model=str(llm_cfg.get("model", "local-placeholder")),
            enabled=bool(llm_cfg.get("enabled", False)),
            host=str(llm_cfg.get("host", "http://localhost:11434")),
            timeout_seconds=int(llm_cfg.get("timeout_seconds", 120)),
            temperature=float(llm_cfg.get("temperature", 0.2)),
        )
        prompt = (
            "Write a concise executive cyber threat narrative in 2-3 paragraphs using only the provided metrics.\n"
            f"Metrics: {metrics}\n"
            f"Category summaries: { {k: (v or {}).get('summary', {}) for k, v in category_payloads.items()} }\n"
            "Do not invent events."
        )
        text = client.summarize(prompt)
        return text if text else None
