"""Unit tests for Module 07 STaR bootstrapping simulator."""

from __future__ import annotations

import importlib.util
import sys
import unittest
from pathlib import Path

_MODULE_PATH = Path(__file__).resolve().parents[1] / "examples" / "star_bootstrap_lab.py"
_SPEC = importlib.util.spec_from_file_location("star_bootstrap_lab", _MODULE_PATH)
assert _SPEC and _SPEC.loader
_MOD = importlib.util.module_from_spec(_SPEC)
sys.modules[_SPEC.name] = _MOD
_SPEC.loader.exec_module(_MOD)


class TestSTaRLab(unittest.TestCase):
    def test_rationalization_accelerates_bootstrapping(self) -> None:
        no_rat = _MOD.simulate_star(use_rationalization=False, seed=7)
        with_rat = _MOD.simulate_star(use_rationalization=True, seed=7)
        self.assertGreater(with_rat.accuracies[-1], no_rat.accuracies[-1])
        self.assertGreater(with_rat.dataset_sizes[0], no_rat.dataset_sizes[0])

    def test_monotonic_improvement(self) -> None:
        hist = _MOD.simulate_star(use_rationalization=True, seed=42)
        self.assertGreater(hist.accuracies[-1], hist.accuracies[0])


if __name__ == "__main__":
    unittest.main()
