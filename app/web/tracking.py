"""Translate pipeline progress_bar events into browser-facing job progress."""

from __future__ import annotations

import time
from collections import deque
from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any


@dataclass(frozen=True)
class Stage:
    key: str
    label: str
    weight: float
    matches: tuple[str, ...] = ()
    """Lowercase status prefixes that belong to this stage."""
    prefixes: tuple[str, ...] = ()
    """progress_bar prefixes owned entirely by this stage."""
    countable: bool = False
    """True when current/total count discrete items (CVEs, feeds, articles)."""


# Ordered stages per pipeline. Weights approximate each stage's share of runtime;
# LLM stages dominate because every record costs a model round trip.
STAGES: dict[str, tuple[Stage, ...]] = {
    "organizational_awareness": (
        Stage("init", "Initializing", 2, ("initializing",)),
        Stage("kev", "Fetching CISA KEV catalog", 3, ("fetching kev",)),
        Stage("nvd_published", "Fetching NVD published CVEs", 8, ("fetching nvd published",)),
        Stage("nvd_modified", "Fetching NVD modified CVEs", 8, ("fetching nvd modified",)),
        Stage("rss", "Parsing RSS feeds", 4, ("parsing rss",)),
        Stage("rss_cves", "Resolving RSS CVEs", 8, ("resolving rss cves", "rss cve resolution"), countable=True),
        Stage("kev_added", "Resolving KEV additions", 2, ("resolving kev additions",), countable=True),
        Stage("cve_org", "Checking CVE.org for new CVEs", 6, ("checking cve.org",), countable=True),
        Stage("epss", "Fetching EPSS scores", 1, ("fetching epss",)),
        Stage("matching", "Matching vendors", 1, ("matching",)),
        Stage("llm", "LLM refinement", 57, prefixes=("OrgAwareness LLM",), countable=True),
        Stage("output", "Writing outputs", 3, ("writing outputs", "done")),
    ),
    "articles": (
        Stage("init", "Initializing", 2, ("initializing",)),
        Stage("feeds", "Fetching RSS feeds", 12, ("fetching rss feeds", "rss fetch"), countable=True),
        Stage("filter", "Filtering by lookback window", 1, ("filtering",)),
        Stage("fetch", "Fetching article pages", 20, ("building records",), countable=True),
        Stage("dedupe", "Deduplicating", 1, ("deduplicating", "dedupe")),
        Stage("llm", "LLM enrichment", 50, ("llm enrichment",), countable=True),
        Stage("process", "Scoring records", 10, ("processing",), countable=True),
        Stage("output", "Writing outputs", 4, ("writing outputs", "done")),
    ),
    "geofeed": (
        Stage("init", "Initializing", 2, ("initializing",)),
        Stage("feeds", "Fetching RSS feeds", 15, ("fetching rss feeds", "rss fetch"), countable=True),
        Stage("filter", "Filtering by lookback window", 1, ("filtering",)),
        Stage("relevance", "Relevance filtering", 2, ("relevance filter",)),
        Stage("preflight", "LLM preflight", 2, ("running llm preflight", "llm preflight")),
        Stage("llm", "LLM enrichment", 63, ("llm enrichment",), countable=True),
        Stage("comparison", "Comparing with previous run", 10, ("running comparison", "comparison")),
        Stage("output", "Writing outputs", 5, ("writing outputs", "done")),
    ),
}

MAX_EVENTS = 12


def _now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


class ProgressTracker:
    """Accumulate pipeline milestones and progress_bar events for one job.

    Callers serialize access (JobManager holds its lock around every call).
    """

    def __init__(self, total: int = 1) -> None:
        self.completed = 0
        self.total = max(1, int(total))
        self.label = "Queued"
        self.records = 0
        self.job_started = time.monotonic()
        self.pipeline: str | None = None
        self.pipeline_slot = 0
        self.events: deque[dict[str, str]] = deque(maxlen=MAX_EVENTS)
        self._reset_stage()

    def _reset_stage(self) -> None:
        self.stage_index: int | None = None
        self.stage_started = time.monotonic()
        self.stage_current = 0
        self.stage_total = 1
        self.last_advance = self.stage_started
        self.status = ""
        self.item: str | None = None

    # -- inputs -------------------------------------------------------------

    def start(self) -> None:
        self.job_started = time.monotonic()
        self.label = "Starting"

    def milestone(self, *, completed: int, total: int, label: str, records: int = 0, pipeline: str | None = None) -> None:
        """Record a pipeline-level milestone from the collection job runner."""
        self.completed = max(0, min(int(completed), int(total)))
        self.total = max(1, int(total))
        self.label = str(label)
        self.records = max(0, int(records))
        if pipeline and pipeline != self.pipeline:
            self.pipeline = pipeline
            self.pipeline_slot = self.completed
            self._reset_stage()
            self._log(f"Started {pipeline.replace('_', ' ')}")
        elif pipeline and self.completed > self.pipeline_slot:
            self._log(f"Completed {pipeline.replace('_', ' ')} ({self.records} records so far)")

    def event(self, event: dict[str, Any]) -> None:
        """Consume one progress_bar event."""
        prefix = str(event.get("prefix") or "")
        status = str(event.get("status") or "")
        current = int(event.get("current") or 0)
        total = max(1, int(event.get("total") or 1))
        stages = STAGES.get(self.pipeline or "", ())
        matched = self._match(stages, prefix, status)

        if matched is not None and matched != self.stage_index:
            if self.stage_index is not None and matched < self.stage_index:
                return  # stages only move forward; ignore stray late events
            self.stage_index = matched
            self.stage_started = time.monotonic()
            self.last_advance = self.stage_started
            self.stage_current = 0
            self.item = None
            self._log(stages[matched].label)

        if current != self.stage_current:
            self.last_advance = time.monotonic()
        self.stage_current = max(0, min(current, total))
        self.stage_total = total
        self.status = status
        if event.get("item"):
            self.item = str(event["item"])
        if " done" in status.lower() or status.lower().startswith("done"):
            self._log(status)

    # -- output -------------------------------------------------------------

    def snapshot(self, *, final: bool = False) -> dict[str, Any]:
        now = time.monotonic()
        elapsed = now - self.job_started
        stages = STAGES.get(self.pipeline or "", ())
        stage = stages[self.stage_index] if stages and self.stage_index is not None else None

        in_pipeline = self.pipeline is not None and self.completed == self.pipeline_slot and self.completed < self.total
        pipeline_fraction = self._pipeline_fraction(stages, self.stage_fraction) if in_pipeline else 0.0
        fraction = 1.0 if final else min(1.0, (self.completed + pipeline_fraction) / self.total)

        next_fraction = None
        item_seconds = None
        stage_eta = None
        if stage is not None and in_pipeline and not final:
            remaining_items = self.stage_total - self.stage_current
            if stage.countable and remaining_items > 0:
                step = (self.stage_current + 1) / self.stage_total
            else:
                step = 1.0
            next_fraction = (self.completed + self._pipeline_fraction(stages, step)) / self.total
            if stage.countable and self.stage_current > 0 and remaining_items > 0:
                item_seconds = max(0.001, (self.last_advance - self.stage_started) / self.stage_current)
                stage_eta = max(0.0, item_seconds * remaining_items - (now - self.last_advance))

        eta = None
        if final:
            eta = 0.0
        elif fraction > 0 and elapsed >= 3:
            seconds_per_unit = elapsed / fraction
            if stage_eta is not None and stage is not None:
                stage_end = (self.completed + self._pipeline_fraction(stages, 1.0)) / self.total
                eta = stage_eta + (1.0 - stage_end) * seconds_per_unit
            elif fraction >= 0.02:
                eta = (1.0 - fraction) * seconds_per_unit

        return {
            "completed": self.total if final else self.completed,
            "total": self.total,
            "label": "Complete" if final else self.label,
            "records": self.records,
            "percent": round(fraction * 100, 2),
            "next_percent": round(next_fraction * 100, 2) if next_fraction is not None else None,
            "pipeline": self.pipeline,
            "pipeline_index": min(self.completed + 1, self.total) if self.pipeline else None,
            "stage": None if stage is None or final else {
                "key": stage.key,
                "label": stage.label,
                "index": (self.stage_index or 0) + 1,
                "count": len(stages),
                "current": self.stage_current,
                "total": self.stage_total,
                "countable": stage.countable,
            },
            "status": "" if final else self.status,
            "item": None if final else self.item,
            "elapsed_seconds": round(elapsed, 1),
            "eta_seconds": round(eta, 1) if eta is not None else None,
            "stage_eta_seconds": round(stage_eta, 1) if stage_eta is not None else None,
            "item_seconds": round(item_seconds, 2) if item_seconds is not None else None,
            "item_elapsed_seconds": round(now - self.last_advance, 1),
            "events": list(self.events),
        }

    # -- helpers ------------------------------------------------------------

    @property
    def stage_fraction(self) -> float:
        return self.stage_current / self.stage_total if self.stage_total else 0.0

    def _pipeline_fraction(self, stages: tuple[Stage, ...], stage_fraction: float) -> float:
        if not stages or self.stage_index is None:
            return 0.0
        weight_total = sum(stage.weight for stage in stages)
        done = sum(stage.weight for stage in stages[: self.stage_index])
        return min(1.0, (done + stages[self.stage_index].weight * stage_fraction) / weight_total)

    @staticmethod
    def _match(stages: tuple[Stage, ...], prefix: str, status: str) -> int | None:
        lowered = status.strip().lower()
        for index, stage in enumerate(stages):
            if prefix in stage.prefixes or any(lowered.startswith(match) for match in stage.matches):
                return index
        return None

    def _log(self, text: str) -> None:
        if text and (not self.events or self.events[-1]["text"] != text):
            self.events.append({"at": _now_iso(), "text": text})
