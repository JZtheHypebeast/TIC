"""Unit tests for articles pipeline."""

from __future__ import annotations

import logging
import tempfile
import unittest
from pathlib import Path

from app.pipelines.articles import run
from app.storage.repository import Repository


class ArticlesPipelineTest(unittest.TestCase):
    """Validates article pipeline stub output."""

    def test_run_writes_json_and_pdf(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            repository = Repository(results_root=Path(tmp))
            result = run(repository, logging.getLogger("test"), {})

            run_dir = Path(result["run_dir"])
            self.assertTrue((run_dir / "articles.json").exists())
            self.assertTrue((run_dir / "articles.pdf").read_bytes().startswith(b"%PDF-"))
            self.assertFalse((run_dir / "articles.md").exists())


if __name__ == "__main__":
    unittest.main()
