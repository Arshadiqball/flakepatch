import tempfile
import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import flakepatch as gate


class GateTests(unittest.TestCase):
    def test_keeps(self):
        with tempfile.TemporaryDirectory() as folder:
            history = [{"test": "test_lease", "result": "fail"}]
            self.assertTrue(gate.ship(folder, history)["saved"])
    def test_refuses(self):
        with tempfile.TemporaryDirectory() as folder:
            history = [{"test": "test_lease", "result": "fail"}, {"test": "test_lease", "result": "pass"}]
            result = gate.ship(folder, history)
            self.assertFalse(result["saved"])
            self.assertFalse((Path(folder) / "kept.txt").exists())


if __name__ == "__main__":
    unittest.main()
