"""Data models for pipeline and reporting outputs."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any


@dataclass(frozen=True)
class RunInfo:
    """Represents one pipeline execution output folder."""

    category: str
    run_dir: Path
    date_key: str
    time_key: str


@dataclass
class PipelineResult:
    """Represents output artifacts of a pipeline run."""

    category: str
    run_info: RunInfo
    payload: dict[str, Any]
    markdown: str
    artifacts: dict[str, Path] = field(default_factory=dict)


@dataclass
class ReportResult:
    """Represents output artifacts of a generated report."""

    report_name: str
    run_info: RunInfo
    markdown: str
    artifacts: dict[str, Path] = field(default_factory=dict)
