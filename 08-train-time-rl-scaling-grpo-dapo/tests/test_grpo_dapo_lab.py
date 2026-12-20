"""Unit tests for Module 08 GRPO & DAPO math utilities."""

from __future__ import annotations

import importlib.util
import sys
import unittest
from pathlib import Path

_MODULE_PATH = Path(__file__).resolve().parents[1] / "examples" / "grpo_dapo_lab.py"
_SPEC = importlib.util.spec_from_file_location("grpo_dapo_lab", _MODULE_PATH)
assert _SPEC and _SPEC.loader
_MOD = importlib.util.module_from_spec(_SPEC)
sys.modules[_SPEC.name] = _MOD
_SPEC.loader.exec_module(_MOD)


class TestGRPODAPOLab(unittest.TestCase):
    def test_grpo_advantages_balanced_and_zero_variance(self) -> None:
        adv = _MOD.grpo_group_advantages([1.0, 0.0, 1.0, 0.0])
        self.assertAlmostEqual(adv[0], 1.0, places=5)
        self.assertAlmostEqual(adv[1], -1.0, places=5)
        self.assertEqual(_MOD.grpo_group_advantages([1.0, 1.0, 1.0]), [0.0, 0.0, 0.0])

    def test_schulman_kl_non_negative(self) -> None:
        self.assertAlmostEqual(_MOD.schulman_kl_estimator(0.5, 0.5), 0.0, places=9)
        self.assertAlmostEqual(_MOD.schulman_kl_estimator(0.8, 0.4), 0.193147, places=5)
        self.assertGreater(_MOD.schulman_kl_estimator(0.2, 0.6), 0.0)

    def test_dapo_dynamic_sampling(self) -> None:
        self.assertTrue(_MOD.dapo_dynamic_sampling_keep([True, False, False]))
        self.assertFalse(_MOD.dapo_dynamic_sampling_keep([True, True, True]))
        self.assertFalse(_MOD.dapo_dynamic_sampling_keep([False, False]))

    def test_dapo_clip_higher_allows_larger_positive_step(self) -> None:
        r = [_MOD.RolloutTokens(ratios=[1.26], advantage=1.0)]
        grpo_val = _MOD.grpo_sample_level_objective(r, eps=0.20)
        dapo_val = _MOD.dapo_token_level_objective(r, eps_low=0.20, eps_high=0.28)
        self.assertAlmostEqual(grpo_val, 1.20, places=6)
        self.assertAlmostEqual(dapo_val, 1.26, places=6)


if __name__ == "__main__":
    unittest.main()
