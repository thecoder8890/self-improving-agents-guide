import importlib.util
import sys
import unittest
from pathlib import Path

_PATH = Path(__file__).resolve().parents[1] / "examples" / "swe_agent_lab.py"
_SPEC = importlib.util.spec_from_file_location("swe_agent_lab", _PATH)
_MOD = importlib.util.module_from_spec(_SPEC)
sys.modules[_SPEC.name] = _MOD
_SPEC.loader.exec_module(_MOD)


class TestSWEAgentLab(unittest.TestCase):
    def test_codemonkeys_filters_weak_tests_and_selects_general_patch(self):
        base_max = lambda xs: max([0] + xs)
        patches = {
            "patch_general": lambda xs: max(xs) if xs else 0,
            "patch_overfit": lambda xs: -1 if xs == [-5, -1] else max([0] + xs),
        }
        tests = {
            "weak": lambda fn: fn([2, 4]) == 4,
            "neg1": lambda fn: fn([-5, -1]) == -1,
            "neg2": lambda fn: fn([-9, -3]) == -3,
        }
        winner, valid_t, scores = _MOD.select_patch_codemonkeys(base_max, patches, tests)
        self.assertNotIn("weak", valid_t)
        self.assertEqual(winner, "patch_general")
        self.assertEqual(scores["patch_general"], 2)

    def test_fast_p_metric(self):
        recs = [
            _MOD.KernelRecord("a", True, 10.0, 5.0),   # 2.0x
            _MOD.KernelRecord("b", True, 10.0, 12.0),  # 0.83x
            _MOD.KernelRecord("c", False, 10.0, 1.0),  # wrong
            _MOD.KernelRecord("d", True, 10.0, 4.0),   # 2.5x
        ]
        self.assertEqual(_MOD.fast_p(recs, 0.0), 0.75)
        self.assertEqual(_MOD.fast_p(recs, 1.0), 0.50)
        self.assertEqual(_MOD.fast_p(recs, 2.0), 0.25)


if __name__ == "__main__":
    unittest.main()
