"""The PDF reader keeps the text of every array form and cannot be hung by one."""

from __future__ import annotations

import subprocess  # nosec B404 - executes only the interpreter and the script below.
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "read-tax-pdf.py"


def read(content: str) -> str:
    """The reader's output for a one-page PDF with this content stream."""
    pdf = (
        "1 0 obj << /Type /Page /MediaBox [0 0 612 792] /Contents 2 0 R >> endobj\n"
        f"2 0 obj << >> stream\n{content}\nendstream endobj\n"
    ).encode("latin-1")
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "page.pdf"
        path.write_bytes(pdf)
        # nosemgrep: python.lang.security.audit.dangerous-subprocess-use-audit.dangerous-subprocess-use-audit
        done = subprocess.run(  # nosec B603 - fixture path, no external input.
            [sys.executable, str(SCRIPT), str(path)],
            capture_output=True, text=True, encoding="utf-8", timeout=10, check=True,
        )
    return done.stdout.strip()


class ReadTaxPdfTests(unittest.TestCase):
    def test_show_arrays_keep_their_text(self) -> None:
        for array, text in (
            ("(Rate ) -20 (30%)", "Rate 30%"),
            ("(see [1]) 5 (note)", "see [1]note"),
            (r"(a\)b) (\[c\]) (d\(e]f)", "a)b[c]d(e]f"),
            ("<41> 3 <4243>", "ABC"),
            ("(outer (inner) end)", "inner"),
            ("", ""),
        ):
            with self.subTest(array=array):
                self.assertEqual(read(f"BT 72 700 Td [{array}] TJ ET"), text)

    def test_an_unfinished_array_does_not_hang_the_reader(self) -> None:
        for piece in ("()", "(])", r"(\(])", r"(\])", "<41>", "(()", r"\("):
            with self.subTest(piece=piece):
                self.assertEqual(read("BT 72 700 Td (before) Tj [" + piece * 60), "before")


if __name__ == "__main__":
    unittest.main()
