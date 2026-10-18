"""Centralized filesystem paths for the TIC application."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class AppPaths:
    """Holds important project paths and ensures required directories exist."""

    root: Path
    config_dir: Path
    results_dir: Path
    ip_reputation_inbox_dir: Path
    ip_reputation_processed_dir: Path

    @classmethod
    def from_project_root(cls, root: Path) -> "AppPaths":
        """Create an `AppPaths` instance from the project root path."""
        config_dir = root / "config"
        results_dir = root / "results"
        ip_reputation_dir = root / "data" / "ip_reputation"
        paths = cls(
            root=root,
            config_dir=config_dir,
            results_dir=results_dir,
            ip_reputation_inbox_dir=ip_reputation_dir / "inbox",
            ip_reputation_processed_dir=ip_reputation_dir / "processed",
        )
        paths.ensure_base_directories()
        return paths

    def ensure_base_directories(self) -> None:
        """Create base directories used by the app if they are missing."""
        self.config_dir.mkdir(parents=True, exist_ok=True)
        self.results_dir.mkdir(parents=True, exist_ok=True)
        self.ip_reputation_inbox_dir.mkdir(parents=True, exist_ok=True)
        self.ip_reputation_processed_dir.mkdir(parents=True, exist_ok=True)

    def category_dir(self, category: str) -> Path:
        """Return the folder for a result category under `results/`."""
        return self.results_dir / category

    def config_file(self, name: str) -> Path:
        """Return a config file path by name."""
        return self.config_dir / name
