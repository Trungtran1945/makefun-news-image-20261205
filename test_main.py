"""Tests for main.py: deterministic, offline copy of news.png to /output/entry.png."""
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SRC_IMAGE = os.path.join(HERE, "news.png")
MAIN = os.path.join(HERE, "main.py")


class TestMain(unittest.TestCase):
    def test_writes_entry_png_matching_committed_bytes(self):
        with tempfile.TemporaryDirectory() as tmp:
            out_dir = os.path.join(tmp, "output")
            env = dict(os.environ, OUTPUT_DIR=out_dir)
            result = subprocess.run(
                [sys.executable, MAIN],
                cwd=HERE,
                env=env,
                capture_output=True,
                text=True,
                timeout=60,
            )
            self.assertEqual(result.returncode, 0, msg=result.stderr)
            out_path = os.path.join(out_dir, "entry.png")
            self.assertTrue(os.path.isfile(out_path), "entry.png not written")
            with open(SRC_IMAGE, "rb") as f:
                expected = f.read()
            with open(out_path, "rb") as f:
                actual = f.read()
            self.assertEqual(actual, expected, "output bytes differ from committed image")
            self.assertTrue(actual.startswith(b"\x89PNG\r\n\x1a\n"), "not a PNG")

    def test_runs_twice_with_identical_bytes(self):
        with tempfile.TemporaryDirectory() as tmp:
            out1 = os.path.join(tmp, "a")
            out2 = os.path.join(tmp, "b")
            for out_dir in (out1, out2):
                env = dict(os.environ, OUTPUT_DIR=out_dir)
                result = subprocess.run(
                    [sys.executable, MAIN],
                    cwd=HERE,
                    env=env,
                    capture_output=True,
                    text=True,
                    timeout=60,
                )
                self.assertEqual(result.returncode, 0, msg=result.stderr)
            with open(os.path.join(out1, "entry.png"), "rb") as f:
                first = f.read()
            with open(os.path.join(out2, "entry.png"), "rb") as f:
                second = f.read()
            self.assertEqual(first, second, "two runs produced different bytes")

    def test_does_not_use_network(self):
        # main.py source must not perform any network access.
        with open(MAIN, "r", encoding="utf-8") as f:
            src = f.read()
        for needle in ("socket", "urllib", "requests", "http", "https"):
            self.assertNotIn(needle, src.lower(), f"network marker {needle!r} in main.py")


if __name__ == "__main__":
    unittest.main()
