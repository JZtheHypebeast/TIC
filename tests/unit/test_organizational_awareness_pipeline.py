"""Unit tests for organizational awareness pipeline."""

from __future__ import annotations

import logging
import tempfile
import unittest
from pathlib import Path

from app.pipelines.organizational_awareness import run
from app.storage.repository import Repository


class OrganizationalAwarenessPipelineTest(unittest.TestCase):
    """Validates organizational awareness pipeline stub output."""

    def test_run_writes_json_and_markdown(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            repository = Repository(results_root=Path(tmp))
            result = run(repository, logging.getLogger("test"), {})

            run_dir = Path(result["run_dir"])
            self.assertTrue((run_dir / "organizational_awareness.json").exists())
            self.assertTrue((run_dir / "organizational_awareness.md").exists())


if __name__ == "__main__":
    unittest.main()
