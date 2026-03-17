"""Integration test for full collection and executive reporting flow."""

from __future__ import annotations

import logging
import tempfile
import unittest
from pathlib import Path

from app.cli.actions import MenuActions
from app.storage.repository import Repository


class FullRunIntegrationTest(unittest.TestCase):
    """Validates end-to-end stub flow without CLI prompts."""

    def test_run_all_then_generate_executive_summary(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            actions = MenuActions(
                repository=Repository(results_root=Path(tmp)),
                logger=logging.getLogger("test"),
                config={},
            )
            outputs = actions.run_all_collections()
            report = actions.generate_executive_summary()

            self.assertEqual(len(outputs), 3)
            self.assertTrue(report.artifacts["markdown"].exists())
            self.assertTrue(report.artifacts["pdf"].exists())


if __name__ == "__main__":
    unittest.main()
