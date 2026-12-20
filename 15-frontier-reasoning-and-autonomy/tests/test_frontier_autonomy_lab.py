import importlib.util
import sys
import unittest
from pathlib import Path

_PATH = Path(__file__).resolve().parents[1] / "examples" / "frontier_autonomy_lab.py"
_SPEC = importlib.util.spec_from_file_location("frontier_autonomy_lab", _PATH)
_MOD = importlib.util.module_from_spec(_SPEC)
sys.modules[_SPEC.name] = _MOD
_SPEC.loader.exec_module(_MOD)


class TestFrontierAutonomyLab(unittest.TestCase):
    def test_neuro_symbolic_search_finds_verified_proof(self):
        proof = _MOD.neuro_symbolic_search(1, 13)
        self.assertIsNotNone(proof)
        val = 1
        for step in proof:
            ok, val = _MOD.formal_verifier_step(val, step)
            self.assertTrue(ok)
        self.assertEqual(val, 13)

    def test_verifier_rejects_invalid_tactic(self):
        ok, val = _MOD.formal_verifier_step(5, "hallucinated_rule")
        self.assertFalse(ok)
        self.assertEqual(val, 5)


if __name__ == "__main__":
    unittest.main()
