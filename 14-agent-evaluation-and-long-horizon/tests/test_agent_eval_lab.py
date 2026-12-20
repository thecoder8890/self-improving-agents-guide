import importlib.util
import sys
import unittest
from pathlib import Path

_PATH = Path(__file__).resolve().parents[1] / "examples" / "agent_eval_lab.py"
_SPEC = importlib.util.spec_from_file_location("agent_eval_lab", _PATH)
_MOD = importlib.util.module_from_spec(_SPEC)
sys.modules[_SPEC.name] = _MOD
_SPEC.loader.exec_module(_MOD)


class TestAgentEvalLab(unittest.TestCase):
    def test_pass_metrics_and_cpst(self):
        trials = [
            _MOD.TrialSummary("t1", [True, True], 0.10),
            _MOD.TrialSummary("t2", [True, False], 0.10),
        ]
        self.assertEqual(_MOD.compute_pass_at_1(trials), 0.75)
        self.assertEqual(_MOD.compute_pass_pow_k(trials), 0.50)
        self.assertAlmostEqual(_MOD.compute_cpst(trials), round(0.20 / 3, 4))

    def test_metr_horizons_and_survival(self):
        h50, h80 = _MOD.metr_horizons(4.0, -1.0)
        self.assertGreater(h50, h80)
        self.assertAlmostEqual(h50, 54.60, places=1)
        self.assertLess(_MOD.trajectory_survival(0.02, 50), 0.40)


if __name__ == "__main__":
    unittest.main()
