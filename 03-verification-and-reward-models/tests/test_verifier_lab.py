"""Unit tests for Module 03 verifier lab."""

from __future__ import annotations

import importlib.util
import sys
import unittest
from pathlib import Path

_MODULE_PATH = Path(__file__).resolve().parents[1] / "examples" / "verifier_lab.py"
_SPEC = importlib.util.spec_from_file_location("verifier_lab", _MODULE_PATH)
assert _SPEC and _SPEC.loader
_MOD = importlib.util.module_from_spec(_SPEC)
sys.modules[_SPEC.name] = _MOD
_SPEC.loader.exec_module(_MOD)


class TestVerifierLab(unittest.TestCase):
    def test_prm_aggregation_rejects_flawed_step(self) -> None:
        clean = _MOD.prm_score_product([0.95, 0.90, 0.92])
        flawed = _MOD.prm_score_product([0.98, 0.15, 0.95])
        self.assertGreater(clean, flawed)
        self.assertAlmostEqual(_MOD.prm_score_min([0.98, 0.15, 0.95]), 0.15)

    def test_math_shepherd_he_and_se(self) -> None:
        he, se = _MOD.math_shepherd_estimate(["42", "41", "42", "40"], "42")
        self.assertEqual(he, 1)
        self.assertAlmostEqual(se, 0.5)
        he0, se0 = _MOD.math_shepherd_estimate(["41", "40"], "42")
        self.assertEqual((he0, se0), (0, 0.0))

    def test_weak_verifier_log_odds_exact(self) -> None:
        ens = _MOD.WeakVerifierEnsemble([0.75, 0.70, 0.60], prior=0.5)
        prob = ens.posterior_prob([1, 1, 0])
        self.assertAlmostEqual(prob, 0.8236, places=3)

    def test_weaver_ensemble_beats_best_individual(self) -> None:
        stats = _MOD.simulate_weaver_ensemble([0.75, 0.70, 0.65, 0.68, 0.72], n_trials=2000, seed=42)
        best_single = max(v for k, v in stats.items() if k != "ensemble_acc")
        self.assertGreater(stats["ensemble_acc"], best_single + 0.08)


if __name__ == "__main__":
    unittest.main()
