"""Unit tests for elastic exporter behavior."""

from __future__ import annotations

import unittest

from app.services.export.elastic_exporter import export_to_elastic


class ElasticExporterTest(unittest.TestCase):
    """Validates disabled and dry-run elastic export paths."""

    def test_export_disabled(self) -> None:
        result = export_to_elastic(
            payload={"items": [{"a": 1}]},
            endpoint="http://localhost:9200",
            index_name="tic_test",
            enabled=False,
        )
        self.assertEqual(result.get("status"), "skipped")
        self.assertEqual(result.get("records"), 1)

    def test_export_dry_run(self) -> None:
        result = export_to_elastic(
            payload={"items": [{"a": 1}, {"b": 2}]},
            endpoint="http://localhost:9200",
            index_name="tic_test",
            enabled=True,
            dry_run=True,
            batch_size=1,
        )
        self.assertEqual(result.get("status"), "dry_run")
        self.assertEqual(result.get("records"), 2)


if __name__ == "__main__":
    unittest.main()
