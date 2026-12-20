import importlib.util
import sys
import unittest
from pathlib import Path

_PATH = Path(__file__).resolve().parents[1] / "examples" / "adas_evolution_lab.py"
_SPEC = importlib.util.spec_from_file_location("adas_evolution_lab", _PATH)
_MOD = importlib.util.module_from_spec(_SPEC)
sys.modules[_SPEC.name] = _MOD
_SPEC.loader.exec_module(_MOD)


class TestADASEvolutionLab(unittest.TestCase):
    def test_qd_score_monotonic_and_fills_multiple_niches(self):
        tasks = [1, 2, 3, 4, 5] * 20
        archive, history = _MOD.run_meta_agent_search(tasks)
        self.assertEqual(history, sorted(history))
        self.assertGreaterEqual(len(archive.grid), 3)

    def test_evolved_arch_beats_cot_baseline(self):
        tasks = [1, 2, 3, 4, 5] * 20
        archive, _ = _MOD.run_meta_agent_search(tasks)
        cot = _MOD.AgentArch("CoT", 1, False, False, "baseline")
        cot_score = _MOD.evaluate_arch(cot, tasks, seed=7)
        best_arch, best_score = archive.best()
        self.assertGreater(best_score, cot_score)
        self.assertEqual(best_arch.name, "ADAS_VoteVerify")


if __name__ == "__main__":
    unittest.main()
