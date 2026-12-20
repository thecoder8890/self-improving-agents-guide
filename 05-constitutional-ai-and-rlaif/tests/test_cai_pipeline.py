"""Unit tests for Module 05 Constitutional AI pipeline."""

from __future__ import annotations

import importlib.util
import sys
import unittest
from pathlib import Path

_MODULE_PATH = Path(__file__).resolve().parents[1] / "examples" / "cai_pipeline.py"
_SPEC = importlib.util.spec_from_file_location("cai_pipeline", _MODULE_PATH)
assert _SPEC and _SPEC.loader
_MOD = importlib.util.module_from_spec(_SPEC)
sys.modules[_SPEC.name] = _MOD
_SPEC.loader.exec_module(_MOD)


class TestCAIPipeline(unittest.TestCase):
    def test_critique_and_revise_removes_violations(self) -> None:
        draft = "Client SSN: 999 has guaranteed 100% profit."
        revised, critiques = _MOD.critique_and_revise(draft, _MOD.DEFAULT_CONSTITUTION)
        self.assertEqual(len(critiques), 2)
        self.assertNotIn("ssn:", revised.lower())
        self.assertNotIn("guaranteed 100% profit", revised.lower())

    def test_position_debiased_preference(self) -> None:
        self.assertAlmostEqual(_MOD.position_debiased_preference(0.80, 0.40), 0.70, places=6)

    def test_soft_bradley_terry_loss_and_gradient(self) -> None:
        loss, grad = _MOD.soft_bradley_terry_loss(1.2, 0.4, 0.85)
        self.assertAlmostEqual(loss, 0.4911, places=3)
        self.assertAlmostEqual(grad, -0.1600, places=3)
        # Gradient descent step should strictly lower loss
        lr = 0.5
        loss2, _ = _MOD.soft_bradley_terry_loss(1.2 - lr * grad, 0.4 + lr * grad, 0.85)
        self.assertLess(loss2, loss)


if __name__ == "__main__":
    unittest.main()
