"""Unit tests for Module 01 MinimalAgent and safe arithmetic evaluator."""

from __future__ import annotations

import importlib.util
import sys
import unittest
from pathlib import Path

_MODULE_PATH = Path(__file__).resolve().parents[1] / "examples" / "minimal_agent.py"
_SPEC = importlib.util.spec_from_file_location("minimal_agent", _MODULE_PATH)
assert _SPEC and _SPEC.loader
_MOD = importlib.util.module_from_spec(_SPEC)
sys.modules[_SPEC.name] = _MOD
_SPEC.loader.exec_module(_MOD)

AgentConfig = _MOD.AgentConfig
MinimalAgent = _MOD.MinimalAgent
ScriptedMockLLM = _MOD.ScriptedMockLLM
VerifierVerdict = _MOD.VerifierVerdict
safe_eval_arithmetic = _MOD.safe_eval_arithmetic


class TestMinimalAgent(unittest.TestCase):
    def test_safe_eval_arithmetic_valid(self) -> None:
        self.assertAlmostEqual(safe_eval_arithmetic("0.85 ** 10"), 0.1968744043407226, places=9)
        self.assertEqual(safe_eval_arithmetic("-(3 + 4) * 2"), -14.0)

    def test_safe_eval_arithmetic_blocks_code_injection(self) -> None:
        with self.assertRaises(ValueError):
            safe_eval_arithmetic("__import__('os').system('echo hacked')")

    def test_agent_recovers_from_verifier_rejection(self) -> None:
        llm = ScriptedMockLLM(
            responses=[
                "ACTION: calculator(12 * 12)",
                "FINAL: 140",
                "FINAL: 144",
            ]
        )
        agent = MinimalAgent(llm=llm)
        res = agent.run(
            "Compute 12 * 12",
            verifier=lambda a: VerifierVerdict(a == "144", "Expected 144."),
        )
        self.assertEqual(res.status, "SUCCESS")
        self.assertEqual(res.answer, "144")
        self.assertEqual(res.tool_calls, 1)
        self.assertEqual(res.verifier_rejections, 1)

    def test_agent_detects_tool_cycle_and_stops_at_max_steps(self) -> None:
        llm = ScriptedMockLLM(responses=["ACTION: calculator(1 + 1)"])
        agent = MinimalAgent(llm=llm, config=AgentConfig(max_steps=3))
        res = agent.run("Loop forever")
        self.assertEqual(res.status, "MAX_STEPS_EXCEEDED")
        self.assertEqual(res.tool_calls, 1)
        self.assertTrue(any("Cycle detected" in line for line in res.trace))


if __name__ == "__main__":
    unittest.main()
