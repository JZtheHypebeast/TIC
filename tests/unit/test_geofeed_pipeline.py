"""Unit tests for geofeed pipeline."""

from __future__ import annotations

import logging
import tempfile
import unittest
from pathlib import Path

from app.pipelines.geofeed import run
from app.storage.repository import Repository


class GeoFeedPipelineTest(unittest.TestCase):
    """Validates geofeed pipeline stub output."""

    def test_run_writes_json_and_pdf(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            repository = Repository(results_root=Path(tmp))
            result = run(repository, logging.getLogger("test"), {})

            run_dir = Path(result["run_dir"])
            self.assertTrue((run_dir / "geofeed.json").exists())
            self.assertTrue((run_dir / "geofeed.pdf").read_bytes().startswith(b"%PDF-"))
            self.assertFalse((run_dir / "geofeed.md").exists())

    def test_compare_requires_llm_when_enabled(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            repository = Repository(results_root=Path(tmp))
            logger = logging.getLogger("test")
            compare_cfg = {
                "geofeed": {
                    "compare_enabled": True,
                    "compare_mode": "latest",
                    "compare_strict": False,
                    "allow_network": False,
                },
                "llm": {"enabled": False, "provider": "stub", "model": "local-placeholder"},
            }
            with self.assertRaises(RuntimeError):
                run(repository, logger, compare_cfg)


if __name__ == "__main__":
    unittest.main()
