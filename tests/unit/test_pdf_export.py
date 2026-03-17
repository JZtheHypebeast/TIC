"""Unit tests for PDF exporter placeholder behavior."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from app.services.export.pdf_exporter import export_pdf_placeholder
from app.storage.repository import Repository


class PdfExportTest(unittest.TestCase):
    """Validates placeholder PDF file generation."""

    def test_pdf_placeholder_file_contains_marker(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            repository = Repository(results_root=Path(tmp))
            output_path = Path(tmp) / "placeholder.pdf"
            pdf_path = export_pdf_placeholder(repository, output_path, "Example", "# Test")

            self.assertTrue(pdf_path.exists())
            self.assertIn("%PDF-PLACEHOLDER", pdf_path.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
