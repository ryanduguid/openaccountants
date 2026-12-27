"""Neither verification workbook turns guide text into a live formula."""

from __future__ import annotations

import contextlib
import importlib.util
import io
import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import openpyxl

ROOT = Path(__file__).resolve().parents[1]
TEXT = '=HYPERLINK("https://example.invalid","30%")'


def load(name: str, path: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class WorkbookTextTests(unittest.TestCase):
    def assert_text_only(self, path: Path, copies: int) -> None:
        workbook = openpyxl.load_workbook(path)
        cells = [cell for sheet in workbook for row in sheet.iter_rows() for cell in row]
        self.assertEqual([cell.coordinate for cell in cells if cell.data_type == "f"], [])
        kept = [cell for cell in cells if cell.value == TEXT]
        self.assertEqual(len(kept), copies)
        self.assertTrue(all(cell.quotePrefix for cell in kept))
        workbook.close()

    def test_json_workbook(self) -> None:
        generator = load("text_generator", "tools/workbooks/generate_workbook.py")
        rows = [{"item": TEXT, "value": TEXT, "ref": TEXT}, {"item": "Rate", "value": "=", "ref": "s 1"}]
        data = {"jurisdiction_code": "XX", "jurisdiction_label": "Synthetic", "skills": [
            {"tab": "Synthetic", "slug": "xx", "sections": [{"section": "First", "rows": rows}]}]}
        with tempfile.TemporaryDirectory() as folder:
            source = Path(folder) / "xx.json"
            source.write_text(json.dumps(data), encoding="utf-8")
            with mock.patch("sys.argv", ["generate_workbook.py", str(source), folder]), \
                    contextlib.redirect_stdout(io.StringIO()):
                generator.main()
            self.assert_text_only(Path(folder) / "XX_Tax_Skills_Verification.xlsx", 3)

    def test_database_workbook(self) -> None:
        builder = load("text_builder", "scripts/build-verification-workbook.py")
        skill = {"slug": "xx-rates", "name": TEXT, "jurisdiction": "XX", "category": "international",
                 "tier": 2, "description": TEXT, "markdown": f"## Rates\n\n{TEXT}\n"}
        keys = {"NEXT_PUBLIC_SUPABASE_URL": "https://example.invalid", "SUPABASE_SERVICE_ROLE_KEY": "unused"}
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "book.xlsx"
            with mock.patch.dict(os.environ, keys), mock.patch.object(builder, "fetch_skills", return_value=[skill]), \
                    contextlib.redirect_stdout(io.StringIO()):
                builder.main(["--slugs", "xx-rates", "--verifier", "A Reviewer", "--output", str(path)])
            self.assert_text_only(path, 4)


if __name__ == "__main__":
    unittest.main()
