"""Offline checks of raw run JSON files (no network, standard library only)."""
from __future__ import annotations

import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class TestRunsJson(unittest.TestCase):
    def test_run_files_are_non_empty_json_lists(self) -> None:
        runs = sorted((ROOT / "runs").glob("run_*.json"))
        self.assertTrue(runs, "No runs/run_*.json files found")
        for path in runs:
            with self.subTest(path=path.relative_to(ROOT)):
                run = json.loads(path.read_text(encoding="utf-8"))
                self.assertIsInstance(run, list)
                self.assertTrue(run, "Run list is empty")


if __name__ == "__main__":
    unittest.main()
