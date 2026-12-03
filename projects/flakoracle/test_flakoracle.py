import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import flakoracle

class FlakeOracleTests(unittest.TestCase):
    def test_mixed_history_is_flake_and_blocks_edit(self):
        history = [
            {"test": "test_retry", "result": "fail"},
            {"test": "test_retry", "result": "pass"},
        ]
        kind = flakoracle.label(history, "test_retry")
        self.assertEqual(kind, "flake")
        with self.assertRaises(RuntimeError):
            flakoracle.allow_edit(kind)

    def test_steady_fail_is_real(self):
        history = [{"test": "test_retry", "result": "fail"}]
        self.assertEqual(flakoracle.label(history, "test_retry"), "real")
        flakoracle.allow_edit("real")

    def test_unknown_test_is_real(self):
        self.assertEqual(flakoracle.label([], "test_new"), "real")

    def test_bad_result_rejected(self):
        with self.assertRaises(ValueError):
            flakoracle.label([{"test": "t", "result": "skip"}], "t")

if __name__ == "__main__":
    unittest.main()
