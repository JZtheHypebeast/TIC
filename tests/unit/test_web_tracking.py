"""Progress tracking tests for browser-facing collection job status."""

from __future__ import annotations

import threading
import time
import unittest
from unittest.mock import patch

from app.core.progress import progress_bar, progress_listener
from app.web.jobs import JobManager
from app.web.tracking import ProgressTracker


class ProgressTrackerTest(unittest.TestCase):
    def test_org_awareness_events_produce_monotonic_stage_progress(self) -> None:
        tracker = ProgressTracker(total=1)
        tracker.start()
        tracker.milestone(completed=0, total=1, label="Running organizational awareness", pipeline="organizational_awareness")
        events = [
            ("OrgAwareness", 0, 100, "initializing", None),
            ("OrgAwareness", 100, 100, "initializing done", None),
            ("OrgAwareness", 0, 100, "fetching KEV IDs", None),
            ("OrgAwareness", 100, 100, "fetching KEV IDs done", None),
            ("OrgAwareness", 0, 100, "fetching NVD published", None),
            ("OrgAwareness", 100, 100, "fetching NVD modified done", None),
            ("OrgAwareness", 3, 10, "resolving RSS CVEs 3/10", None),
            ("OrgAwareness", 100, 100, "matching done (4 CVEs)", None),
            ("OrgAwareness LLM", 0, 4, "LLM refinement 0/4", None),
            ("OrgAwareness LLM", 1, 4, "total CVE: 1/4 | time left: ETA 03s | CVE: CVE-2026-0001", "CVE-2026-0002"),
            ("OrgAwareness LLM", 2, 4, "total CVE: 2/4 | time left: ETA 02s | CVE: CVE-2026-0002", "CVE-2026-0003"),
        ]
        percents = []
        for prefix, current, total, status, item in events:
            tracker.event({"prefix": prefix, "current": current, "total": total, "status": status, "item": item})
            percents.append(tracker.snapshot()["percent"])

        self.assertEqual(percents, sorted(percents))
        snapshot = tracker.snapshot()
        self.assertEqual(snapshot["stage"]["key"], "llm")
        self.assertEqual((snapshot["stage"]["current"], snapshot["stage"]["total"]), (2, 4))
        self.assertTrue(snapshot["stage"]["countable"])
        self.assertEqual(snapshot["item"], "CVE-2026-0003")
        self.assertGreater(snapshot["next_percent"], snapshot["percent"])
        self.assertIsNotNone(snapshot["item_seconds"])
        self.assertIn("LLM refinement", [event["text"] for event in snapshot["events"]])

    def test_earlier_stage_events_do_not_move_progress_backwards(self) -> None:
        tracker = ProgressTracker(total=1)
        tracker.milestone(completed=0, total=1, label="Running geofeed", pipeline="geofeed")
        tracker.event({"prefix": "GeoFeed", "current": 0, "total": 5, "status": "LLM enrichment 0/5"})
        before = tracker.snapshot()["percent"]
        tracker.event({"prefix": "GeoFeed", "current": 0, "total": 100, "status": "initializing"})
        self.assertEqual(tracker.snapshot()["stage"]["key"], "llm")
        self.assertEqual(tracker.snapshot()["percent"], before)

    def test_multi_pipeline_jobs_split_percent_by_pipeline(self) -> None:
        tracker = ProgressTracker(total=3)
        tracker.milestone(completed=1, total=3, label="Completed organizational awareness", pipeline="organizational_awareness")
        tracker.milestone(completed=1, total=3, label="Running articles", pipeline="articles")
        self.assertAlmostEqual(tracker.snapshot()["percent"], 33.33, places=2)
        self.assertEqual(tracker.snapshot()["pipeline_index"], 2)
        self.assertEqual(tracker.snapshot(final=True)["percent"], 100.0)


class ProgressListenerTest(unittest.TestCase):
    def test_listener_receives_progress_bar_events_including_item(self) -> None:
        received = []
        with patch("sys.stderr"), progress_listener(received.append):
            progress_bar(1, 2, prefix="GeoFeed", status="total entries: 1/2", item="Strait closure")
        with patch("sys.stderr"):
            progress_bar(2, 2, prefix="GeoFeed", status="after listener removed")
        self.assertEqual(received, [{"prefix": "GeoFeed", "current": 1, "total": 2, "status": "total entries: 1/2", "item": "Strait closure"}])

    def test_job_manager_exposes_live_stage_progress(self) -> None:
        manager = JobManager()
        reached = threading.Event()
        release = threading.Event()

        def action(progress):
            progress(completed=0, total=1, label="Running organizational awareness", pipeline="organizational_awareness")
            with patch("sys.stderr"):
                progress_bar(0, 3, prefix="OrgAwareness LLM", status="LLM refinement 0/3", item="CVE-2026-1111")
            reached.set()
            release.wait(timeout=3)
            progress(completed=1, total=1, label="Completed organizational awareness", records=2, pipeline="organizational_awareness")
            return {"run_dir": "results/organizational_awareness/20261026/120000"}

        job = manager.submit("organizational_awareness", action)
        self.assertTrue(reached.wait(timeout=2))
        running = manager.get(job.id).progress
        self.assertEqual(running["stage"]["label"], "LLM refinement")
        self.assertEqual(running["item"], "CVE-2026-1111")
        self.assertGreater(running["percent"], 0)
        release.set()
        deadline = time.monotonic() + 3
        while manager.get(job.id).status != "completed" and time.monotonic() < deadline:
            time.sleep(0.01)
        finished = manager.get(job.id).progress
        self.assertEqual(finished["percent"], 100.0)
        self.assertEqual(finished["records"], 2)
        manager.shutdown()


if __name__ == "__main__":
    unittest.main()
