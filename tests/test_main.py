"""Local checks for the entry program: gate + determinism."""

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


if __name__ == "__main__":
    unittest.main()
