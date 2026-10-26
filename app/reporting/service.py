"""Report generation orchestration."""

from __future__ import annotations

import logging
from collections import Counter
from datetime import datetime, timedelta
from typing import Callable

from app.models.results import ReportResult
from app.reporting.builders import (
    articles_builder,
    executive_summary_builder,
    geofeed_builder,
    organizational_awareness_builder,
)
from app.services.llm.client import LLMClient
from app.services.llm.prompts.reporting import build_executive_summary_prompt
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
        self.logger.info("Reporting: category report start category=%s", category)
        try:
            latest = self.repository.latest_run_dir(category)
            if latest is None:
                self.logger.warning("Reporting: no runs found for category=%s; generating empty report", category)
                payload = {
                    "category": category,
                    "generated_at": "n/a",
                    "summary": {},
                    "items": [],
                }
            else:
                payload_path = latest / f"{category}.json"
                if payload_path.exists():
                    payload = self.repository.read_json(payload_path)
                    item_count = len(payload.get("items", [])) if isinstance(payload.get("items"), list) else 0
                    self.logger.info(
                        "Reporting: loaded latest category payload category=%s path=%s items=%s",
                        category,
                        payload_path,
                        item_count,
                    )
                else:
                    self.logger.warning(
                        "Reporting: latest run exists but payload missing category=%s path=%s; using empty report",
                        category,
                        payload_path,
                    )
                    payload = {
                        "category": category,
                        "generated_at": "n/a",
                        "summary": {},
                        "items": [],
                    }

            builder = self._category_builder(category)
            markdown = builder(payload)
            result = self._write_report_artifacts(report_name=category, markdown=markdown)
            self.logger.info(
                "Reporting: category report success category=%s markdown=%s pdf=%s",
                category,
                result.artifacts.get("markdown"),
                result.artifacts.get("pdf"),
            )
            return result
        except Exception as exc:
            self.logger.error("Reporting: category report failed category=%s error=%s", category, exc, exc_info=True)
            raise

    def generate_executive_summary(self, lookback_days: int | None = None) -> ReportResult:
        """Generate executive summary from category outputs inside a lookback window."""
        days = self._resolve_exec_lookback_days(lookback_days)
        self.logger.info("Reporting: executive summary start lookback_days=%s", days)
        try:
            category_payloads = self._load_category_payloads_for_window(days)
            self._log_exec_input_health(category_payloads, days)

            metrics = self._compute_exec_metrics(category_payloads)
            self.logger.info("Reporting: executive summary metrics=%s", metrics)

            llm_brief = self._generate_exec_brief(category_payloads, metrics, days)
            if llm_brief is None:
                self.logger.warning("Reporting: executive summary LLM brief unavailable (disabled or fallback mode)")
            else:
                highlights = llm_brief.get("key_highlights", [])
                actions = llm_brief.get("recommended_actions", [])
                self.logger.info(
                    "Reporting: executive summary LLM brief generated summary_chars=%s posture=%s highlights=%s actions=%s",
                    len(str(llm_brief.get("executive_summary", ""))),
                    bool(str(llm_brief.get("risk_posture", "")).strip()),
                    len(highlights) if isinstance(highlights, list) else 0,
                    len(actions) if isinstance(actions, list) else 0,
                )
            markdown = executive_summary_builder.build_report(
                category_payloads,
                metrics=metrics,
                llm_brief=llm_brief,
                lookback_days=days,
            )
            result = self._write_report_artifacts(report_name="executive_summary", markdown=markdown)
            self.logger.info(
                "Reporting: executive summary success lookback_days=%s markdown=%s pdf=%s",
                days,
                result.artifacts.get("markdown"),
                result.artifacts.get("pdf"),
            )
            return result
        except Exception as exc:
            self.logger.error("Reporting: executive summary failed lookback_days=%s error=%s", days, exc, exc_info=True)
            raise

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
    def _compute_exec_metrics(category_payloads: dict[str, dict | None]) -> dict[str, object]:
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
            "top_threat_actors": ReportingService._top_threat_actors(category_payloads, limit=3),
        }

    def _generate_exec_brief(
        self,
        category_payloads: dict[str, dict | None],
        metrics: dict[str, object],
        lookback_days: int,
    ) -> dict[str, object] | None:
        """Generate structured LLM executive text blocks from hard metrics and signals."""
        reporting_cfg = self.config.get("reports", {}) if isinstance(self.config, dict) else {}
        enabled = bool(reporting_cfg.get("llm_executive_narrative_enabled", True))
        required = bool(reporting_cfg.get("llm_executive_narrative_required", True))
        if not enabled:
            return None

        llm_cfg = self.config.get("llm", {}) if isinstance(self.config, dict) else {}
        client = LLMClient(
            provider=str(llm_cfg.get("provider", "stub")),
            model=str(llm_cfg.get("model", "local-placeholder")),
            enabled=bool(llm_cfg.get("enabled", False)),
            host=str(llm_cfg.get("host", "http://localhost:11434")),
            timeout_seconds=int(llm_cfg.get("timeout_seconds", 120)),
            num_ctx=int(llm_cfg.get("num_ctx", 12288)),
            num_predict=int(llm_cfg.get("num_predict", 3072)),
            temperature=float(llm_cfg.get("temperature", 0.2)),
        )
        prompt = build_executive_summary_prompt(
            lookback_days=lookback_days,
            metrics=metrics,
            category_payloads=category_payloads,
        )
        try:
            raw = client.generate_json(prompt=prompt, schema="json", temperature=0.1)
        except RuntimeError as exc:
            if required:
                raise RuntimeError(f"Executive summary LLM content required but generation failed: {exc}") from exc
            self.logger.warning("Executive summary LLM generation failed: %s", exc)
            return None
        normalized = self._normalize_exec_brief(raw)
        if normalized is None and required:
            raise RuntimeError("Executive summary LLM content required but returned invalid/empty JSON.")
        sanitized = self._sanitize_exec_brief(normalized)
        sanitized = self._ensure_actionable_recommendations(sanitized, metrics)
        if sanitized is not None and normalized != sanitized:
            self.logger.warning("Reporting: executive summary LLM brief sanitized due to unsupported claims.")
        return sanitized

    def _resolve_exec_lookback_days(self, lookback_days: int | None) -> int:
        """Resolve executive summary lookback days from argument/config with safe fallback."""
        reporting_cfg = self.config.get("reports", {}) if isinstance(self.config, dict) else {}
        configured = reporting_cfg.get("executive_summary_default_days", 7)
        if lookback_days is None:
            try:
                return max(1, int(configured))
            except (TypeError, ValueError):
                return 7
        try:
            return max(1, int(lookback_days))
        except (TypeError, ValueError):
            return 7

    def _load_category_payloads_for_window(self, lookback_days: int) -> dict[str, dict | None]:
        """Load and aggregate category payloads from runs in the selected lookback window."""
        cutoff = datetime.now() - timedelta(days=lookback_days)
        categories = ["organizational_awareness", "articles", "geofeed"]
        payloads: dict[str, dict | None] = {}

        for category in categories:
            in_window_runs = [
                run_dir
                for run_dir in self.repository.list_run_dirs(category)
                if self._run_dir_timestamp(run_dir) >= cutoff
            ]
            self.logger.info(
                "Reporting: category window scan category=%s lookback_days=%s runs_in_window=%s",
                category,
                lookback_days,
                len(in_window_runs),
            )

            if not in_window_runs:
                payloads[category] = None
                continue

            in_window_runs = sorted(in_window_runs)
            merged_items: list[dict] = []
            merged_summary: dict[str, int] = {"runs_considered": 0, "items_total": 0}
            latest_generated_at = "n/a"

            for run_dir in in_window_runs:
                payload_path = run_dir / f"{category}.json"
                if not payload_path.exists():
                    self.logger.warning(
                        "Reporting: missing category payload in run window category=%s run_dir=%s",
                        category,
                        run_dir,
                    )
                    continue

                payload = self.repository.read_json(payload_path)
                if not isinstance(payload, dict):
                    self.logger.warning(
                        "Reporting: invalid category payload shape category=%s path=%s",
                        category,
                        payload_path,
                    )
                    continue

                items = payload.get("items", [])
                if isinstance(items, list):
                    merged_items.extend([item for item in items if isinstance(item, dict)])
                merged_summary["runs_considered"] += 1
                merged_summary["items_total"] = len(merged_items)
                generated_at = str(payload.get("generated_at", "")).strip()
                if generated_at:
                    latest_generated_at = generated_at

            if merged_summary["runs_considered"] == 0:
                payloads[category] = None
                continue

            payloads[category] = {
                "category": category,
                "generated_at": latest_generated_at,
                "summary": merged_summary,
                "items": merged_items,
            }
            self.logger.info(
                "Reporting: category aggregation complete category=%s runs_considered=%s items_total=%s",
                category,
                merged_summary["runs_considered"],
                merged_summary["items_total"],
            )

        return payloads

    @staticmethod
    def _normalize_exec_brief(raw: dict[str, object] | None) -> dict[str, object] | None:
        """Validate and normalize structured executive brief LLM output."""
        if not isinstance(raw, dict):
            return None

        out: dict[str, object] = {}
        for key in ("executive_summary", "risk_posture"):
            value = raw.get(key)
            if isinstance(value, str) and value.strip():
                out[key] = value.strip()

        for key in ("key_highlights", "recommended_actions"):
            value = raw.get(key)
            if not isinstance(value, list):
                continue
            cleaned = [item.strip() for item in value if isinstance(item, str) and item.strip()]
            if cleaned:
                out[key] = cleaned[:6]

        return out or None

    @staticmethod
    def _sanitize_exec_brief(brief: dict[str, object] | None) -> dict[str, object] | None:
        """Remove/replace risky unsupported phrasing from LLM executive brief."""
        if not isinstance(brief, dict):
            return None

        trend_fragments = (
            "increase",
            "increased",
            "decrease",
            "decreased",
            "up by",
            "down by",
        )
        attribution_fragments = ("our environment",)
        uniqueness_fragments = ("unique mention", "unique ioc")

        def clean_text(text: str, *, allow_trend_words: bool) -> str:
            value = text.strip()
            lowered = value.lower()
            blocked = any(fragment in lowered for fragment in attribution_fragments) or any(
                fragment in lowered for fragment in uniqueness_fragments
            )
            if not allow_trend_words:
                blocked = blocked or any(fragment in lowered for fragment in trend_fragments)
            if blocked:
                return (
                    "Statement adjusted due to unsupported trend/attribution wording; "
                    "refer to aggregate metrics and data coverage for validated facts."
                )
            # Normalize wording to avoid implying internal compromise certainty.
            normalized = value
            replacements = {
                "CVEs have been exploited": "KEV-linked CVEs were observed in the reporting window",
                "cves have been exploited": "KEV-linked CVEs were observed in the reporting window",
                "known exploited CVEs": "KEV-linked CVEs",
                "known exploited cves": "KEV-linked CVEs",
                "top threat actors identified": "most frequently referenced threat actors in this reporting window",
                "our threat intelligence analysis has identified": "Threat intelligence monitoring indicates",
            }
            for source, target in replacements.items():
                normalized = normalized.replace(source, target)
            return normalized

        out: dict[str, object] = {}
        for key in ("executive_summary", "risk_posture"):
            value = brief.get(key)
            if isinstance(value, str) and value.strip():
                out[key] = clean_text(value, allow_trend_words=False)

        for key in ("key_highlights", "recommended_actions"):
            value = brief.get(key)
            if not isinstance(value, list):
                continue
            cleaned_list: list[str] = []
            for item in value:
                if not isinstance(item, str):
                    continue
                text = item.strip()
                if not text:
                    continue
                cleaned_list.append(clean_text(text, allow_trend_words=(key == "recommended_actions")))
            if cleaned_list:
                out[key] = cleaned_list[:6]

        return out or None

    @staticmethod
    def _ensure_actionable_recommendations(
        brief: dict[str, object] | None,
        metrics: dict[str, object],
    ) -> dict[str, object] | None:
        """Ensure recommendations are concrete; replace generic output with deterministic actions."""
        if not isinstance(brief, dict):
            return brief

        raw = brief.get("recommended_actions")
        if not isinstance(raw, list):
            brief["recommended_actions"] = ReportingService._deterministic_recommendations(metrics)
            return brief

        recommendations = [str(item).strip() for item in raw if isinstance(item, str) and item.strip()]
        if not recommendations:
            brief["recommended_actions"] = ReportingService._deterministic_recommendations(metrics)
            return brief

        generic_markers = (
            "review",
            "consider",
            "improve",
            "enhance",
            "awareness",
            "best practices",
            "plan to",
        )
        actionable = []
        for item in recommendations:
            lowered = item.lower()
            has_time = any(token in lowered for token in ("within", "by ", "24h", "48h", "7 day", "30 day", "weekly"))
            has_owner = any(token in lowered for token in ("owner:", "team", "soc", "vulnerability", "risk", "ir", "secops"))
            too_generic = any(marker in lowered for marker in generic_markers)
            if has_time and has_owner and not too_generic:
                actionable.append(item)

        if len(actionable) >= 3:
            brief["recommended_actions"] = actionable[:6]
            return brief

        brief["recommended_actions"] = ReportingService._deterministic_recommendations(metrics)
        return brief

    @staticmethod
    def _deterministic_recommendations(metrics: dict[str, object]) -> list[str]:
        """Build concrete fallback recommendations from hard metrics."""
        kev = int(metrics.get("known_exploited_cves", 0) or 0)
        iocs = int(metrics.get("article_ioc_count", 0) or 0)
        high = int(metrics.get("high_priority_or_risk", 0) or 0)
        geofeed_action = int(metrics.get("geofeed_action_required", 0) or 0)
        actors = metrics.get("top_threat_actors", [])
        actor_names = []
        if isinstance(actors, list):
            for actor in actors:
                if isinstance(actor, dict):
                    name = str(actor.get("name", "")).strip()
                    if name:
                        actor_names.append(name)
        actor_text = ", ".join(actor_names[:3]) if actor_names else "recent top actors"

        out = [
            f"Within 48h, Owner: Vulnerability Management Team -> patch/mitigate all {kev} KEV-linked CVEs and report closure status in the next risk review.",
            f"Within 24h, Owner: SOC Team -> deploy and validate detections for {iocs} recent IOCs and run focused hunts for {actor_text}.",
            f"By next weekly governance meeting, Owner: SecOps Lead -> triage all {high} high-priority indicators with documented risk decisions.",
        ]
        if geofeed_action == 0:
            out.append(
                "Within 7 days, Owner: Intelligence Lead -> remediate GeoFeed coverage gap and confirm minimum daily ingestion to reduce blind spots."
            )
        else:
            out.append(
                f"Within 24h, Owner: Risk Team -> action {geofeed_action} GeoFeed action-required item(s) and track completion in incident governance."
            )
        return out

    @staticmethod
    def _top_threat_actors(category_payloads: dict[str, dict | None], limit: int = 3) -> list[dict[str, object]]:
        """Return top threat actors by mention count across aggregated category items."""
        counts: Counter[str] = Counter()
        canonical: dict[str, str] = {}

        for category in ("articles", "geofeed", "organizational_awareness"):
            payload = category_payloads.get(category)
            if not isinstance(payload, dict):
                continue
            items = payload.get("items")
            if not isinstance(items, list):
                continue
            for item in items:
                if not isinstance(item, dict):
                    continue
                names: set[str] = set()
                direct = item.get("threat_actor")
                if isinstance(direct, str) and direct.strip():
                    names.add(direct.strip())
                actors = item.get("threat_actors")
                if isinstance(actors, list):
                    for actor in actors:
                        if isinstance(actor, str) and actor.strip():
                            names.add(actor.strip())
                        elif isinstance(actor, dict):
                            name = actor.get("name")
                            if isinstance(name, str) and name.strip():
                                names.add(name.strip())
                for name in names:
                    key = name.lower()
                    canonical.setdefault(key, name)
                    counts[key] += 1

        ranked = counts.most_common(limit)
        return [{"name": canonical.get(key, key), "count": count} for key, count in ranked]

    def _log_exec_input_health(self, category_payloads: dict[str, dict | None], lookback_days: int) -> None:
        """Log health indicators for executive-summary input coverage."""
        coverage: dict[str, dict[str, int]] = {}
        total_items = 0
        for category in ("organizational_awareness", "articles", "geofeed"):
            payload = category_payloads.get(category)
            if not isinstance(payload, dict):
                coverage[category] = {"runs_considered": 0, "items": 0}
                continue
            summary = payload.get("summary", {})
            runs = int(summary.get("runs_considered", 0)) if isinstance(summary, dict) else 0
            items = payload.get("items", [])
            item_count = len(items) if isinstance(items, list) else 0
            total_items += item_count
            coverage[category] = {"runs_considered": runs, "items": item_count}

        self.logger.info(
            "Reporting: executive input coverage lookback_days=%s total_items=%s by_category=%s",
            lookback_days,
            total_items,
            coverage,
        )

    @staticmethod
    def _run_dir_timestamp(run_dir: object) -> datetime:
        """Parse repository run directory timestamp or return minimum datetime on parse failure."""
        if not hasattr(run_dir, "parts"):
            return datetime.min

        try:
            parts = getattr(run_dir, "parts")
            date_key = str(parts[-2])
            time_key = str(parts[-1])
            return datetime.strptime(f"{date_key}{time_key}", "%Y%m%d%H%M%S")
        except (AttributeError, IndexError, TypeError, ValueError):
            return datetime.min
