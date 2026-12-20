import importlib.util
import sys
import unittest
from pathlib import Path

_PATH = Path(__file__).resolve().parents[1] / "examples" / "search_deep_research_lab.py"
_SPEC = importlib.util.spec_from_file_location("search_deep_research_lab", _PATH)
_MOD = importlib.util.module_from_spec(_SPEC)
sys.modules[_SPEC.name] = _MOD
_SPEC.loader.exec_module(_MOD)


class TestSearchDeepResearchLab(unittest.TestCase):
    def test_behavioral_clustering_selects_true_solution(self):
        cands = [
            _MOD.CandidateProgram("wrong_1", lambda x: 2 * x, 0.2),
            _MOD.CandidateProgram("wrong_2", lambda x: 2 * x, 0.2),
            _MOD.CandidateProgram("wrong_3", lambda x: 2 * x, 0.2),
            _MOD.CandidateProgram("right_1", lambda x: x * x, 0.95),
            _MOD.CandidateProgram("right_2", lambda x: int(x ** 2), 0.90),
        ]
        winner, clusters = _MOD.behavioral_cluster_select(cands, [(0, 0), (2, 4)], [3, 5, 7])
        self.assertEqual(len(clusters), 2)
        self.assertEqual(winner.name, "right_1")

    def test_reason_in_documents_strips_noise(self):
        out = _MOD.reason_in_documents("q", "Noise: abc. FACT: Grounded answer. Noise: xyz.")
        self.assertIn("FACT: Grounded answer", out)
        self.assertNotIn("Noise:", out)


if __name__ == "__main__":
    unittest.main()
