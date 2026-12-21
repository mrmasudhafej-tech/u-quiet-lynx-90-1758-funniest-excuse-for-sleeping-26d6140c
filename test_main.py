import tempfile
import unittest
from pathlib import Path

from main import LINE, write_entry


class TestEntry(unittest.TestCase):
    def test_length_gate(self):
        self.assertGreaterEqual(len(LINE), 1)
        self.assertLessEqual(len(LINE), 140)

    def test_single_line(self):
        self.assertNotIn("\n", LINE)
        self.assertNotIn("\r", LINE)
        self.assertEqual(LINE.strip(), LINE)

    def test_content(self):
        self.assertIn("alarm", LINE.lower())
        self.assertTrue(LINE.endswith("."))

    def test_deterministic_write(self):
        with tempfile.TemporaryDirectory() as tmp:
            first = Path(tmp) / "a" / "entry.txt"
            second = Path(tmp) / "b" / "entry.txt"
            write_entry(first)
            write_entry(second)
            self.assertEqual(first.read_bytes(), second.read_bytes())
            self.assertEqual(first.read_text(encoding="utf-8"), LINE + "\n")


if __name__ == "__main__":
    unittest.main()
