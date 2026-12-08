"""Local checks for the entry program: the gate and determinism.

The sealed scorer accepts /output/entry.txt only when it is UTF-8 text
of 1 to 1000 characters and not only whitespace, and the grading runs
the program twice, so the output must be byte-identical across runs.
"""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def run_program(out_path: Path) -> str:
    env = {"OUTPUT_PATH": str(out_path), "PATH": "/usr/bin:/bin"}
    subprocess.run(
        [sys.executable, str(ROOT / "main.py")],
        check=True, env=env, capture_output=True, text=True,
    )
    return out_path.read_text(encoding="utf-8")


class TestEntry(unittest.TestCase):
    def test_gate_valid_utf8_1_to_1000_chars(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "entry.txt"
            text = run_program(out)
            self.assertTrue(1 <= len(text) <= 1000, len(text))
            self.assertTrue(text.strip(), "entry is whitespace only")

    def test_deterministic_two_runs(self):
        with tempfile.TemporaryDirectory() as tmp:
            a = run_program(Path(tmp) / "a.txt")
            b = run_program(Path(tmp) / "b.txt")
            self.assertEqual(a, b)

    def test_formula_covers_the_brief(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "entry.txt"
            text = run_program(out)
            for needle in (
                "strict mode", "Result", "tsc --noEmit",
                "eslint --max-warnings 0", "proof table",
                "[APP]", "[STACK]", "[FEATURES]",
            ):
                self.assertIn(needle, text, needle)


if __name__ == "__main__":
    unittest.main()
