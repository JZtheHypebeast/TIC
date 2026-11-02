"""Report generation orchestration."""

from __future__ import annotations

import logging
import re
from datetime import datetime
from typing import Any, Callable

from app.models.results import ReportResult
from app.reporting.builders import (
    articles_builder,
    executive_summary_builder,
    geofeed_builder,
    organizational_awareness_builder,
)
from app.reporting.builders import articles_pdf, geofeed_pdf
from app.reporting.builders.executive_pdf import build_pdf
from app.reporting.builders.pdf_layout import organization_name
from app.reporting.builders.pdf_layout import report_marking
from app.reporting.executive_stats import compute_executive_stats, deterministic_brief, report_facts, risk_level
from app.services.llm.client import LLMClient
from app.services.llm.prompts.reporting import build_executive_summary_prompt
from app.services.export.markdown_exporter import export_markdown
from app.services.export.pdf_exporter import export_pdf_placeholder
from app.storage.repository import Repository
from app.storage.run_logs import logs_root_for


BuilderFn = Callable[[dict], str]
# Pipelines whose report is a designed PDF; the others get a plain PDF of their Markdown.
DESIGNED_PDFS: dict[str, Callable[..., bytes]] = {"geofeed": geofeed_pdf.build_pdf, "articles": articles_pdf.build_pdf}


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
            designed = DESIGNED_PDFS.get(category)
            document = designed(payload, organization=self._organization(), marking=report_marking(self.config, category)) if designed else None
            result = self._write_report_artifacts(report_name=category, markdown=markdown, document=document)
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
        """Executive report (PDF, Markdown and the underlying figures) over every collection run in the window."""
        days = self._resolve_exec_lookback_days(lookback_days)
        self.logger.info("Reporting: executive report start lookback_days=%s", days)
        try:
            results_root = self.repository.results_root
            stats = compute_executive_stats(results_root, logs_root_for(results_root), days, profile=self._profile_name())
            self.logger.info("Reporting: executive window=%s..%s totals=%s", stats["window"]["start"], stats["window"]["end"], stats["totals"])
            brief = self._executive_brief(stats)
            organization = self._organization()
            generated = datetime.now()
            markdown = executive_summary_builder.build_report(stats, brief, organization=organization, generated=generated)

            run_info = self.repository.create_run_dir("reporting")
            pdf_path = self.repository.write_bytes(
                run_info.run_dir / "executive_summary.pdf",
                build_pdf(stats, brief, organization=organization, generated=generated, marking=report_marking(self.config, "executive")),
            )
            md_path = export_markdown(self.repository, run_info.run_dir / "executive_summary.md", markdown)
            data_path = self.repository.write_json(run_info.run_dir / "executive_summary.json", {"stats": stats, "brief": brief})
            self.logger.info("Reporting: executive report success lookback_days=%s pdf=%s", days, pdf_path)
            return ReportResult(
                report_name="executive_summary",
                run_info=run_info,
                markdown=markdown,
                artifacts={"pdf": pdf_path, "markdown": md_path, "data": data_path},
            )
        except Exception as exc:
            self.logger.error("Reporting: executive report failed lookback_days=%s error=%s", days, exc, exc_info=True)
            raise

    def _write_report_artifacts(self, report_name: str, markdown: str, document: bytes | None = None) -> ReportResult:
        run_info = self.repository.create_run_dir("reporting")
        md_path = export_markdown(self.repository, run_info.run_dir / f"{report_name}.md", markdown)
        if document is not None:
            pdf_path = self.repository.write_bytes(run_info.run_dir / f"{report_name}.pdf", document)
        else:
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

    def _executive_brief(self, stats: dict[str, Any]) -> dict[str, Any]:
        """LLM narrative where available; any part it leaves out (or that fails the checks) uses computed wording."""
        fallback = deterministic_brief(stats)
        drafted = self._generate_exec_brief(stats)
        if drafted is None:
            return {**fallback, "source": "computed"}
        actions = self._ensure_actionable_recommendations(drafted, fallback["recommended_actions"]) or {}
        facts = " ".join(report_facts(stats))
        # The posture must state the computed level and give a reason; a bare or different level is replaced.
        posture = self._supported_by(str(drafted.get("risk_posture") or ""), facts)
        if not posture.lower().startswith(risk_level(stats).lower()) or len(posture.split()) < 6:
            posture = fallback["risk_posture"]
        summary = self._supported_by(str(drafted.get("executive_summary") or ""), facts)
        return {
            "executive_summary": summary if len(summary.split()) >= 25 else fallback["executive_summary"],
            "risk_posture": posture,
            "recommended_actions": actions.get("recommended_actions") or fallback["recommended_actions"],
            "source": "llm",
        }

    def _generate_exec_brief(self, stats: dict[str, Any]) -> dict[str, object] | None:
        """Generate structured LLM executive text blocks from the report's figures."""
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
            facts=report_facts(stats),
            risk_level=risk_level(stats),
            organization=self._organization(),
            sector=str(stats.get("profile") or ""),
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
        if sanitized is not None and normalized != sanitized:
            self.logger.warning("Reporting: executive summary LLM brief sanitized due to unsupported claims.")
        return sanitized

    def _organization(self) -> str:
        return organization_name(self.config)

    def _profile_name(self) -> str:
        runtime = self.config.get("runtime", {}) if isinstance(self.config, dict) else {}
        source = self.config.get("source_profile", {}) if isinstance(self.config, dict) else {}
        return str((runtime or {}).get("active_profile") or (source or {}).get("name") or "")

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
        """Drop sentences with unsupported trend, attribution or uniqueness claims; soften certainty wording.

        Only the offending sentences go, so one bad sentence does not discard the whole narrative.
        """
        if not isinstance(brief, dict):
            return None

        trend_fragments = ("increase", "decrease", "up by", "down by")
        blocked_fragments = ("our environment", "unique mention", "unique ioc")
        replacements = {
            "CVEs have been exploited": "KEV-linked CVEs were observed in the reporting window",
            "cves have been exploited": "KEV-linked CVEs were observed in the reporting window",
            "top threat actors identified": "most frequently referenced threat actors in this reporting window",
            "our threat intelligence analysis has identified": "Threat intelligence monitoring indicates",
        }

        def clean_text(text: str, *, allow_trend_words: bool) -> str:
            paragraphs = []
            for paragraph in re.split(r"\n\s*\n", text.strip()):
                kept = []
                for sentence in re.split(r"(?<=[.!?])\s+", " ".join(paragraph.split())):
                    lowered = sentence.lower()
                    if any(fragment in lowered for fragment in blocked_fragments):
                        continue
                    if not allow_trend_words and any(fragment in lowered for fragment in trend_fragments):
                        continue
                    for source, target in replacements.items():
                        sentence = sentence.replace(source, target)
                    kept.append(sentence)
                if kept:
                    paragraphs.append(" ".join(kept))
            return "\n\n".join(paragraphs)

        out: dict[str, object] = {}
        for key in ("executive_summary", "risk_posture"):
            value = brief.get(key)
            if isinstance(value, str) and value.strip():
                cleaned = clean_text(value, allow_trend_words=False)
                if cleaned:
                    out[key] = cleaned

        for key in ("key_highlights", "recommended_actions"):
            value = brief.get(key)
            if not isinstance(value, list):
                continue
            cleaned_list = [clean_text(item, allow_trend_words=(key == "recommended_actions")) for item in value if isinstance(item, str) and item.strip()]
            cleaned_list = [item for item in cleaned_list if item]
            if cleaned_list:
                out[key] = cleaned_list[:6]

        return out or None

    @staticmethod
    def _supported_by(text: str, facts: str) -> str:
        """Drop sentences that use a number the facts do not contain (the model sometimes invents or merges figures)."""
        known = {number.replace(",", "") for number in re.findall(r"\d+(?:[.,]\d+)*", facts)}
        paragraphs = []
        for paragraph in re.split(r"\n\s*\n", text.strip()):
            kept = [
                sentence
                for sentence in re.split(r"(?<=[.!?])\s+", " ".join(paragraph.split()))
                if all(number.replace(",", "") in known for number in re.findall(r"\d+(?:[.,]\d+)*", sentence))
            ]
            if kept:
                paragraphs.append(" ".join(kept))
        return "\n\n".join(paragraphs)

    @staticmethod
    def _ensure_actionable_recommendations(brief: dict[str, object] | None, fallback: list[str]) -> dict[str, object] | None:
        """Keep LLM recommendations only when at least three are concrete; otherwise use the fallback actions."""
        if not isinstance(brief, dict):
            return brief

        raw = brief.get("recommended_actions")
        recommendations = [str(item).strip() for item in raw if isinstance(item, str) and item.strip()] if isinstance(raw, list) else []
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

        brief["recommended_actions"] = actionable[:6] if len(actionable) >= 3 else list(fallback)
        return brief
