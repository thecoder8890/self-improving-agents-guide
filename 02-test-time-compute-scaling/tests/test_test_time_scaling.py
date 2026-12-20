"""Unit tests for Module 02 test-time compute scaling utilities."""

from __future__ import annotations

import importlib.util
import sys
import unittest
from pathlib import Path

_MODULE_PATH = Path(__file__).resolve().parents[1] / "examples" / "test_time_scaling.py"
_SPEC = importlib.util.spec_from_file_location("test_time_scaling", _MODULE_PATH)
assert _SPEC and _SPEC.loader
_MOD = importlib.util.module_from_spec(_SPEC)
sys.modules[_SPEC.name] = _MOD
_SPEC.loader.exec_module(_MOD)


class TestTestTimeScaling(unittest.TestCase):
    def test_unbiased_pass_at_k_exact(self) -> None:
        self.assertAlmostEqual(_MOD.unbiased_pass_at_k(20, 2, 5), 1.0 - 210 / 380, places=9)
        self.assertEqual(_MOD.unbiased_pass_at_k(10, 10, 3), 1.0)
        self.assertEqual(_MOD.unbiased_pass_at_k(10, 0, 3), 0.0)
        self.assertEqual(_MOD.unbiased_pass_at_k(5, 3, 3), 1.0)

    def test_unbiased_pass_at_k_validation(self) -> None:
        with self.assertRaises(ValueError):
            _MOD.unbiased_pass_at_k(5, 2, 6)

    def test_weighted_best_of_n_beats_majority_when_wrong_mode_dominates(self) -> None:
        cands = [
            _MOD.Candidate("wrong", 0.2, False),
            _MOD.Candidate("wrong", 0.2, False),
            _MOD.Candidate("wrong", 0.2, False),
            _MOD.Candidate("right", 0.9, True),
            _MOD.Candidate("right", 0.9, True),
        ]
        self.assertEqual(_MOD.majority_vote(cands), "wrong")
        self.assertEqual(_MOD.weighted_best_of_n(cands), "right")

    def test_benchmark_reproducibility(self) -> None:
        r1 = _MOD.run_benchmark(seed=123)
        r2 = _MOD.run_benchmark(seed=123)
        self.assertEqual(r1, r2)
        self.assertGreaterEqual(r1["uniform_bon_acc"], r1["uniform_mv_acc"])


if __name__ == "__main__":
    unittest.main()
