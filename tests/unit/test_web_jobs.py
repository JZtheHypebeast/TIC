"""Background job lifecycle tests using controlled actions only."""

from __future__ import annotations

import threading
import time
import unittest

from app.web.jobs import JobManager


class JobManagerTest(unittest.TestCase):
    def test_progress_tracks_reported_milestones_and_result(self) -> None:
        manager = JobManager()
        started = threading.Event()
        release = threading.Event()

        def action(progress):
            started.set()
            progress(completed=0, total=3, label="Running first pipeline", records=0)
            release.wait(timeout=3)
            progress(completed=1, total=3, label="Completed first pipeline", records=4)
            return [{"run_dir": "results/first/20261018/120000"}]

        job = manager.submit("all", action, total=3)
        self.assertTrue(started.wait(timeout=2))
        running = manager.get(job.id)
        self.assertIsNotNone(running)
        self.assertEqual(running.status, "running")
        self.assertEqual(running.progress["completed"], 0)
        release.set()
        self._wait_for_status(manager, job.id, "completed")
        finished = manager.get(job.id)
        self.assertEqual(finished.progress["completed"], 3)
        self.assertEqual(finished.progress["records"], 4)
        self.assertEqual(finished.result[0]["run_dir"], "results/first/20261018/120000")
        manager.shutdown()

    def test_zero_argument_actions_remain_supported(self) -> None:
        manager = JobManager()
        job = manager.submit("test", lambda: {"ok": True})
        self._wait_for_status(manager, job.id, "completed")
        self.assertEqual(manager.get(job.id).result, {"ok": True})
        manager.shutdown()

    @staticmethod
    def _wait_for_status(manager: JobManager, job_id: str, expected: str) -> None:
        deadline = time.monotonic() + 3
        while time.monotonic() < deadline:
            job = manager.get(job_id)
            if job and job.status == expected:
                return
            time.sleep(0.01)
        raise AssertionError(f"Job did not reach {expected} status")


if __name__ == "__main__":
    unittest.main()
