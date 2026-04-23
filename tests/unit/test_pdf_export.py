"""Unit tests for PDF exporter behavior."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from app.services.export.pdf_exporter import export_pdf_placeholder
from app.storage.repository import Repository


class PdfExportTest(unittest.TestCase):
    """Validates PDF file generation."""

    def test_pdf_export_writes_pdf_signature(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            repository = Repository(results_root=Path(tmp))
            output_path = Path(tmp) / "placeholder.pdf"
            pdf_path = export_pdf_placeholder(repository, output_path, "Example", "# Test")

            self.assertTrue(pdf_path.exists())
            blob = pdf_path.read_bytes()
            self.assertTrue(blob.startswith(b"%PDF-1.4"))
            self.assertIn(b"%%EOF", blob)


if __name__ == "__main__":
    unittest.main()
