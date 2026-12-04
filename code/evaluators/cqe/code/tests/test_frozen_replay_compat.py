from __future__ import annotations

import importlib.util
from pathlib import Path
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
REPLAY = ROOT / "scripts" / "frozen_full15_offline_replay.py"
SPEC = importlib.util.spec_from_file_location("frozen_full15_offline_replay", REPLAY)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError(f"Cannot load {REPLAY}")
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class FrozenReplayCompatibilityTests(unittest.TestCase):
    def test_csv_comparison_is_numeric_but_not_permissive(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            expected = root / "expected.csv"
            actual = root / "actual.csv"
            expected.write_text("name,value\nrow,0.48\n", encoding="utf-8")
            actual.write_text("name,value\nrow,0.4800000000000001\n", encoding="utf-8")
            self.assertTrue(MODULE.reports_equivalent(actual, expected))

            actual.write_text("name,value\nrow,0.480001\n", encoding="utf-8")
            self.assertFalse(MODULE.reports_equivalent(actual, expected))

            actual.write_text("name,value\nother,0.48\n", encoding="utf-8")
            self.assertFalse(MODULE.reports_equivalent(actual, expected))


if __name__ == "__main__":
    unittest.main()
