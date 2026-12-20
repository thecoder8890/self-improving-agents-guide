import importlib.util
import sys
import unittest
from pathlib import Path

_PATH = Path(__file__).resolve().parents[1] / "examples" / "alphaevolve_lab.py"
_SPEC = importlib.util.spec_from_file_location("alphaevolve_lab", _PATH)
_MOD = importlib.util.module_from_spec(_SPEC)
sys.modules[_SPEC.name] = _MOD
_SPEC.loader.exec_module(_MOD)


class TestAlphaEvolveLab(unittest.TestCase):
    def test_evolution_reduces_bin_count(self):
        results = _MOD.run_evolution()
        for _, res in results:
            self.assertTrue(res.valid)
        self.assertGreater(results[0][1].total_bins, results[1][1].total_bins)
        self.assertGreaterEqual(results[1][1].total_bins, results[2][1].total_bins)

    def test_evaluator_rejects_cheating_program(self):
        cheater = "def pack_bins(items, capacity):\n    return [[items[0]]]"
        res = _MOD.evaluate_cascade(cheater, [([4, 6, 5], 10)])
        self.assertFalse(res.valid)
        self.assertEqual(res.fitness, float("-inf"))


if __name__ == "__main__":
    unittest.main()
