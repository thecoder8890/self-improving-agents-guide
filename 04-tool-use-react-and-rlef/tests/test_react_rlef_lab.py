"""Unit tests for Module 04 ReAct + RLEF sandboxed code lab."""

from __future__ import annotations

import importlib.util
import sys
import unittest
from pathlib import Path

_MODULE_PATH = Path(__file__).resolve().parents[1] / "examples" / "react_rlef_lab.py"
_SPEC = importlib.util.spec_from_file_location("react_rlef_lab", _MODULE_PATH)
assert _SPEC and _SPEC.loader
_MOD = importlib.util.module_from_spec(_SPEC)
sys.modules[_SPEC.name] = _MOD
_SPEC.loader.exec_module(_MOD)


class TestReActRLEFLab(unittest.TestCase):
    def test_multi_turn_repair_succeeds_on_hidden_tests(self) -> None:
        pub = "assert sq(3) == 9\n"
        hid = "assert sq(3) == 9\nassert sq(-4) == 16\n"
        agent = _MOD.ReActCodeAgent(
            scripted_codes=[
                "def sq(x): return x * 2",
                "def sq(x): return x * x",
            ]
        )
        res = agent.run_episode(pub, hid, max_turns=3)
        self.assertEqual(res.turns_used, 2)
        self.assertTrue(res.public_passed)
        self.assertEqual(res.hidden_reward, 1.0)

    def test_hidden_tests_catch_public_overfitting(self) -> None:
        pub = "assert sq(3) == 9\n"
        hid = "assert sq(3) == 9\nassert sq(5) == 25\n"
        agent = _MOD.ReActCodeAgent(scripted_codes=["def sq(x): return 9"])
        res = agent.run_episode(pub, hid, max_turns=2)
        self.assertTrue(res.public_passed)
        self.assertEqual(res.hidden_reward, 0.0)

    def test_rlef_loss_mask_zeros_environment_tokens(self) -> None:
        segs = [
            _MOD.EpisodeSegment("assistant", "def f(): return 1"),
            _MOD.EpisodeSegment("environment", "AssertionError failed test"),
        ]
        toks, mask = _MOD.build_rlef_loss_mask(segs)
        self.assertEqual(len(toks), 7)
        self.assertEqual(mask, [1, 1, 1, 1, 0, 0, 0])

    def test_sandbox_enforces_timeout(self) -> None:
        runner = _MOD.SandboxedPythonRunner(timeout_sec=0.3)
        res = runner.evaluate("while True: pass", "")
        self.assertFalse(res.passed)
        self.assertIn("TimeoutError", res.feedback)


if __name__ == "__main__":
    unittest.main()
