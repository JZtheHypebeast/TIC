"""CLI action handlers for TIC workflows."""

from __future__ import annotations

import logging
import os
from copy import deepcopy
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from app.core.progress import spinner, stage
from app.core.settings import load_settings, save_user_overrides
from app.pipelines import articles as articles_pipeline
from app.pipelines import geofeed as geofeed_pipeline
from app.pipelines import organizational_awareness as org_pipeline
from app.reporting.service import ReportingService
from app.services.llm.client import LLMClient
from app.services.ip_reputation import IPReputationService
from app.storage.repository import Repository
from app.web.server import serve as serve_web_ui


DISPLAY_CATEGORIES = ["organizational_awareness", "articles", "geofeed", "reporting", "ip_reputation"]


@dataclass
class MenuActions:
    """Encapsulates side-effecting menu actions."""

    repository: Repository
    logger: logging.Logger
    config: dict[str, Any]

    def __post_init__(self) -> None:
        self.reporting = ReportingService(repository=self.repository, logger=self.logger, config=self.config)
        project_root = self.repository.results_root.parent
        reputation_root = project_root / "data" / "ip_reputation"
        self.ip_reputation = IPReputationService(
            repository=self.repository,
            inbox_dir=reputation_root / "inbox",
            processed_dir=reputation_root / "processed",
        )

    def lookup_ip_reputation(self, address: str) -> dict[str, Any]:
        """Look up one user-entered IP using configured provider environment keys."""
        with stage("Looking up IP reputation"):
            return self.ip_reputation.lookup_manual(address)

    def ip_reputation_inbox_files(self) -> list[Path]:
        """List supported files waiting in the IP reputation inbox."""
        return self.ip_reputation.list_inbox_files()

    def scan_ip_reputation_inbox(self, file_names: set[str] | None = None) -> list[dict[str, Any]]:
        """Analyze selected supported inbox files and persist reports."""
        with stage("Scanning IP reputation inbox"):
            return self.ip_reputation.scan_inbox(file_names=file_names)

    def run_organizational_awareness(self, lookback_hours: int | None = None) -> dict[str, Any]:
        """Run the organizational awareness collection pipeline."""
        with stage("Running Organizational Awareness collection"):
            run_config = self._config_with_lookback("organizational_awareness", lookback_hours)
            return org_pipeline.run(self.repository, self.logger, run_config)

    def run_articles(self, lookback_hours: int | None = None) -> dict[str, Any]:
        """Run the articles collection pipeline."""
        with stage("Running Articles collection"):
            run_config = self._config_with_lookback("articles", lookback_hours)
            return articles_pipeline.run(self.repository, self.logger, run_config)

    def run_geofeed(self, lookback_hours: int | None = None) -> dict[str, Any]:
        """Run the geofeed collection pipeline."""
        with stage("Running GeoFeed collection"):
            run_config = self._config_with_lookback("geofeed", lookback_hours)
            return geofeed_pipeline.run(self.repository, self.logger, run_config)

    def run_all_collections(self, lookback_hours: int | None = None) -> list[dict[str, Any]]:
        """Run all collection pipelines."""
        with stage("Running all collection pipelines"):
            with spinner("Processing pipelines"):
                org_config = self._config_with_lookback("organizational_awareness", lookback_hours)
                art_config = self._config_with_lookback("articles", lookback_hours)
                geo_config = self._config_with_lookback("geofeed", lookback_hours)
                return [
                    org_pipeline.run(self.repository, self.logger, org_config),
                    articles_pipeline.run(self.repository, self.logger, art_config),
                    geofeed_pipeline.run(self.repository, self.logger, geo_config),
                ]

    def run_collection_job(self, category: str, lookback_hours: int, report_progress) -> list[dict[str, Any]]:
        """Run browser-triggered collections and publish only completed, real results."""
        methods = {
            "organizational_awareness": org_pipeline.run,
            "articles": articles_pipeline.run,
            "geofeed": geofeed_pipeline.run,
        }
        selected = list(methods) if category == "all" else [category]
        if not selected or any(name not in methods for name in selected):
            raise ValueError("Choose a supported collection")
        outputs: list[dict[str, Any]] = []
        total = len(selected)
        records = 0
        job_config = deepcopy(self.config)
        for index, name in enumerate(selected, start=1):
            report_progress(completed=index - 1, total=total, label=f"Running {name.replace('_', ' ')}", records=records, pipeline=name)
            run_config = deepcopy(job_config)
            block = run_config.setdefault(name, {})
            if isinstance(block, dict):
                block["lookback_hours"] = int(lookback_hours)
            with stage(f"Running {name.replace('_', ' ')} collection"):
                output = methods[name](self.repository, self.logger, run_config)
            records += _count_run_records(Path(output["run_dir"]), name)
            outputs.append(output)
            report_progress(completed=index, total=total, label=f"Completed {name.replace('_', ' ')}", records=records, pipeline=name)
        return outputs

    def generate_category_report(self, category: str):
        """Generate a report for a single category."""
        with stage(f"Generating {category} report"):
            return self.reporting.generate_category_report(category)

    def generate_executive_summary(self, lookback_days: int | None = None):
        """Generate the executive summary report."""
        with stage("Generating executive summary"):
            return self.reporting.generate_executive_summary(lookback_days=lookback_days)

    def latest_result_folders(self) -> dict[str, str]:
        """Return the latest result directory path for each display category."""
        latest: dict[str, str] = {}
        for category in DISPLAY_CATEGORIES:
            path = self.repository.latest_run_dir(category)
            latest[category] = str(path) if path else "No runs found"
        return latest

    def test_connections(self) -> str:
        """Run lightweight offline connection checks and return LLM preview string."""
        llm_cfg = self.config.get("llm", {})
        client = LLMClient(
            provider=str(llm_cfg.get("provider", "stub")),
            model=str(llm_cfg.get("model", "local-placeholder")),
            enabled=bool(llm_cfg.get("enabled", False)),
            host=str(llm_cfg.get("host", "http://localhost:11434")),
            timeout_seconds=int(llm_cfg.get("timeout_seconds", 120)),
            num_ctx=int(llm_cfg.get("num_ctx", 12288)),
            num_predict=int(llm_cfg.get("num_predict", 3072)),
        )
        try:
            return client.summarize("test connectivity")
        except RuntimeError as exc:
            return f"Connection failed: {exc}"

    def open_web_ui(self) -> None:
        """Start the local TIC browser interface until the user stops it."""
        serve_web_ui(self, self.repository.results_root, self.config)

    def active_source_profile(self) -> dict[str, Any]:
        """Return active source profile runtime metadata."""
        runtime = self.config.get("sources_runtime", {})
        return runtime if isinstance(runtime, dict) else {}

    def available_profiles(self) -> list[str]:
        """Return list of profile names detected by settings loader."""
        runtime = self.config.get("runtime", {})
        if not isinstance(runtime, dict):
            return []
        profiles = runtime.get("available_profiles", [])
        if not isinstance(profiles, list):
            return []
        return [str(name) for name in profiles]

    def active_profile_name(self) -> str:
        """Return active profile name shown in CLI configuration views."""
        runtime = self.config.get("runtime", {})
        if not isinstance(runtime, dict):
            return "standard"
        return str(runtime.get("active_profile", "standard"))

    def switch_profile(self, profile_name: str) -> tuple[bool, str]:
        """Switch active source profile for current CLI session by reloading config."""
        selected = str(profile_name).strip()
        if not selected:
            return False, "Profile name cannot be empty."

        available = self.available_profiles()
        if available and selected not in available:
            return False, f"Unknown profile: {selected}"

        runtime = self.config.get("runtime", {})
        config_dir_value = runtime.get("config_dir") if isinstance(runtime, dict) else None
        if not config_dir_value:
            return False, "Cannot switch profile: runtime config path is missing."

        config_dir = Path(str(config_dir_value))
        if not config_dir.exists():
            return False, f"Cannot switch profile: config directory not found ({config_dir})."

        try:
            save_user_overrides(config_dir, {"profiles": {"default": selected}})
        except (OSError, ValueError) as exc:
            return False, f"Could not persist profile selection: {exc}"
        os.environ["TIC_PROFILE"] = selected
        loaded = load_settings(config_dir).data
        self.config.clear()
        self.config.update(loaded)
        self.reporting.config = self.config
        return True, f"Active profile switched to: {selected}"

    def _config_with_lookback(self, category: str, lookback_hours: int | None) -> dict[str, Any]:
        """Return per-run config with optional lookback override for one category."""
        if lookback_hours is None:
            return self.config
        run_config = deepcopy(self.config)
        block = run_config.setdefault(category, {})
        if isinstance(block, dict):
            block["lookback_hours"] = int(lookback_hours)
        return run_config


def _count_run_records(run_dir: Path, category: str) -> int:
    """Count actual list records in the pipeline's persisted JSON result."""
    import json

    path = run_dir / f"{category}.json"
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return 0

    def count(value: Any) -> int:
        if isinstance(value, dict):
            for key in ("items", "articles", "matches", "vulnerabilities", "records", "results", "indicators"):
                records = value.get(key)
                if isinstance(records, list):
                    return len(records)
            return sum(count(item) for item in value.values())
        if isinstance(value, list):
            return len(value)
        return 0

    return count(payload)
