"""CLI action handlers for TIC workflows."""

from __future__ import annotations

import logging
import os
from copy import deepcopy
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from app.core.progress import spinner, stage
from app.core.settings import load_settings
from app.pipelines import articles as articles_pipeline
from app.pipelines import geofeed as geofeed_pipeline
from app.pipelines import organizational_awareness as org_pipeline
from app.reporting.service import ReportingService
from app.services.llm.client import LLMClient
from app.storage.repository import Repository


DISPLAY_CATEGORIES = ["organizational_awareness", "articles", "geofeed", "reporting"]


@dataclass
class MenuActions:
    """Encapsulates side-effecting menu actions."""

    repository: Repository
    logger: logging.Logger
    config: dict[str, Any]

    def __post_init__(self) -> None:
        self.reporting = ReportingService(repository=self.repository, logger=self.logger, config=self.config)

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
        )
        try:
            return client.summarize("test connectivity")
        except RuntimeError as exc:
            return f"Connection failed: {exc}"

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
