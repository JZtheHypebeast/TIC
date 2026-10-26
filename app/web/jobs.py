"""Process-local background execution for web-triggered collection jobs."""

from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from datetime import datetime, timezone
import inspect
from threading import Lock
from uuid import uuid4
from typing import Any, Callable

from app.core.progress import progress_listener
from app.web.tracking import ProgressTracker


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()


@dataclass
class Job:
    id: str
    kind: str
    status: str = "queued"
    created_at: str = field(default_factory=_now)
    started_at: str | None = None
    finished_at: str | None = None
    result: Any = None
    error: str | None = None
    progress: dict[str, Any] = field(default_factory=lambda: {"completed": 0, "total": 1, "label": "Queued", "records": 0})

    def to_dict(self) -> dict[str, Any]:
        values = vars(self).copy()
        values["progress"] = dict(self.progress)
        return values


class JobManager:
    """Run one collection job at a time without blocking HTTP requests."""

    def __init__(self) -> None:
        self._executor = ThreadPoolExecutor(max_workers=1, thread_name_prefix="tic-collection")
        self._jobs: dict[str, Job] = {}
        self._trackers: dict[str, ProgressTracker] = {}
        self._lock = Lock()
        self._closed = False

    def submit(self, kind: str, action: Callable[[Callable[..., None]], Any], *, total: int = 1) -> Job:
        with self._lock:
            if self._closed:
                raise RuntimeError("Collection worker is shutting down")
            job = Job(id=uuid4().hex, kind=kind, progress={"completed": 0, "total": total, "label": "Queued", "records": 0})
            self._jobs[job.id] = job
            self._trackers[job.id] = ProgressTracker(total)
            self._executor.submit(self._run, job, action)
        return job

    def shutdown(self) -> None:
        """Cancel queued jobs and wait for the running job before CLI resumes."""
        with self._lock:
            if self._closed:
                return
            self._closed = True
        self._executor.shutdown(wait=True, cancel_futures=True)
        with self._lock:
            for job in self._jobs.values():
                if job.status == "queued":
                    job.status = "cancelled"
                    job.finished_at = _now()

    def get(self, job_id: str) -> Job | None:
        with self._lock:
            job = self._jobs.get(job_id)
            return Job(**self._export(job)) if job else None

    def list(self) -> list[dict[str, Any]]:
        with self._lock:
            return [self._export(job) for job in sorted(self._jobs.values(), key=lambda item: item.created_at, reverse=True)[:50]]

    def _export(self, job: Job) -> dict[str, Any]:
        """Serialize a job, refreshing live progress (elapsed time, ETA) for running jobs. Caller holds the lock."""
        tracker = self._trackers.get(job.id)
        if job.status == "running" and tracker is not None:
            job.progress = tracker.snapshot()
        return job.to_dict()

    def _run(self, job: Job, action: Callable[[Callable[..., None]], Any]) -> None:
        with self._lock:
            job.status = "running"
            job.started_at = _now()
            tracker = self._trackers[job.id]
            tracker.start()
            job.progress = tracker.snapshot()

        def report_progress(*, completed: int, total: int, label: str, records: int = 0, pipeline: str | None = None) -> None:
            with self._lock:
                tracker.milestone(completed=completed, total=total, label=label, records=records, pipeline=pipeline)
                job.progress = tracker.snapshot()

        def on_progress_event(event: dict[str, Any]) -> None:
            with self._lock:
                tracker.event(event)
        try:
            try:
                accepts_progress = bool(inspect.signature(action).parameters)
            except (TypeError, ValueError):
                accepts_progress = True
            with progress_listener(on_progress_event):
                result = action(report_progress) if accepts_progress else action()  # type: ignore[call-arg]
            with self._lock:
                job.result = _json_safe(result)
                job.status = "completed"
                job.progress = tracker.snapshot(final=True)
        except Exception as exc:  # surfaced to the browser as a job error
            with self._lock:
                job.error = str(exc)
                job.status = "failed"
                job.progress = tracker.snapshot()
        finally:
            with self._lock:
                job.finished_at = _now()


def _json_safe(value: Any) -> Any:
    if hasattr(value, "__dataclass_fields__"):
        return {key: _json_safe(item) for key, item in vars(value).items()}
    if isinstance(value, dict):
        return {str(key): _json_safe(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [_json_safe(item) for item in value]
    if hasattr(value, "as_posix"):
        return str(value)
    if isinstance(value, (str, int, float, bool)) or value is None:
        return value
    return str(value)
