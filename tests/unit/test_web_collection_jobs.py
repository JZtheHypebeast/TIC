"""Background collection orchestration tests with mocked pipeline runners."""

from __future__ import annotations

import io
import json
import logging
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from app.cli.actions import MenuActions
from app.storage.repository import Repository


class WebCollectionJobTest(unittest.TestCase):
    def test_run_all_reports_real_pipeline_completions_and_record_counts(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            actions = MenuActions(Repository(root / "results"), logging.getLogger("test-web-collection"), {"llm": {"enabled": True}})
            observed: list[dict[str, object]] = []

            def fake_run(category):
                def run(repository, logger, config):
                    run_dir = repository.results_root / category / "20261018" / "120000"
                    run_dir.mkdir(parents=True, exist_ok=True)
                    (run_dir / f"{category}.json").write_text(
                        json.dumps({"category": category, "items": [{"id": "one"}, {"id": "two"}]}),
                        encoding="utf-8",
                    )
                    return {"category": category, "run_dir": str(run_dir)}
                return run

            with patch("app.cli.actions.org_pipeline.run", side_effect=fake_run("organizational_awareness")), \
                 patch("app.cli.actions.articles_pipeline.run", side_effect=fake_run("articles")), \
                 patch("app.cli.actions.geofeed_pipeline.run", side_effect=fake_run("geofeed")), \
                 redirect_stdout(io.StringIO()):
                result = actions.run_collection_job("all", 24, lambda **progress: observed.append(progress))

            self.assertEqual(len(result), 3)
            completed = [item for item in observed if str(item["label"]).startswith("Completed")]
            self.assertEqual([item["completed"] for item in completed], [1, 2, 3])
            self.assertEqual([item["records"] for item in completed], [2, 4, 6])
            self.assertEqual([item["total"] for item in completed], [3, 3, 3])


if __name__ == "__main__":
    unittest.main()
