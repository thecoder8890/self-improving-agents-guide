"""Minimal offline-runnable closed-loop AI agent with safe tool use and verification."""

from __future__ import annotations

import ast
import operator
import re
from collections.abc import Callable
from dataclasses import dataclass, field
from typing import Protocol

_ALLOWED_BINOPS: dict[type[ast.operator], Callable[[float, float], float]] = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
}
_ALLOWED_UNARYOPS: dict[type[ast.unaryop], Callable[[float], float]] = {
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
}


def safe_eval_arithmetic(expression: str) -> float:
    """Safely evaluate a basic arithmetic expression via AST allow-listing."""
    node = ast.parse(expression.strip(), mode="eval").body

    def _eval(n: ast.AST) -> float:
        if isinstance(n, ast.Constant) and isinstance(n.value, (int, float)):
            return float(n.value)
        if isinstance(n, ast.BinOp) and type(n.op) in _ALLOWED_BINOPS:
            left = _eval(n.left)
            right = _eval(n.right)
            if isinstance(n.op, ast.Pow) and abs(right) > 100:
                raise ValueError("Exponent too large")
            return _ALLOWED_BINOPS[type(n.op)](left, right)
        if isinstance(n, ast.UnaryOp) and type(n.op) in _ALLOWED_UNARYOPS:
            return _ALLOWED_UNARYOPS[type(n.op)](_eval(n.operand))
        raise ValueError(f"Disallowed AST node: {type(n).__name__}")

    return _eval(node)


class LLMProvider(Protocol):
    def generate(self, history: list[str]) -> str: ...


@dataclass
class ScriptedMockLLM:
    """Deterministic mock provider for offline testing and demos."""

    responses: list[str]
    _cursor: int = 0

    def generate(self, history: list[str]) -> str:
        if self._cursor >= len(self.responses):
            return self.responses[-1]
        out = self.responses[self._cursor]
        self._cursor += 1
        return out


@dataclass(frozen=True)
class VerifierVerdict:
    passed: bool
    feedback: str = ""


@dataclass(frozen=True)
class AgentConfig:
    max_steps: int = 6


@dataclass
class AgentResult:
    status: str
    answer: str | None
    steps: int
    tool_calls: int
    verifier_rejections: int
    trace: list[str] = field(default_factory=list)


class MinimalAgent:
    """Bounded perceive-reason-act-verify agent loop."""

    _ACTION_RE = re.compile(r"ACTION:\s*(\w+)\((.*)\)\s*$", re.DOTALL)
    _FINAL_RE = re.compile(r"FINAL:\s*(.+)$", re.DOTALL)

    def __init__(
        self,
        llm: LLMProvider,
        tools: dict[str, Callable[[str], str]] | None = None,
        config: AgentConfig | None = None,
    ) -> None:
        self.llm = llm
        self.tools = tools or {"calculator": lambda arg: str(safe_eval_arithmetic(arg))}
        self.config = config or AgentConfig()

    def run(
        self,
        task: str,
        verifier: Callable[[str], VerifierVerdict] | None = None,
    ) -> AgentResult:
        trace = [f"USER: {task}"]
        seen_calls: set[tuple[str, str]] = set()
        tool_calls = 0
        verifier_rejections = 0

        for step in range(1, self.config.max_steps + 1):
            reply = self.llm.generate(trace).strip()
            trace.append(f"ASSISTANT[{step}]: {reply}")

            final_match = self._FINAL_RE.search(reply)
            if final_match:
                candidate = final_match.group(1).strip()
                if verifier is None:
                    return AgentResult("SUCCESS", candidate, step, tool_calls, verifier_rejections, trace)
                verdict = verifier(candidate)
                if verdict.passed:
                    return AgentResult("SUCCESS", candidate, step, tool_calls, verifier_rejections, trace)
                verifier_rejections += 1
                trace.append(f"OBSERVATION: Verifier rejected candidate. {verdict.feedback}")
                continue

            action_match = self._ACTION_RE.search(reply)
            if action_match:
                tool_name, raw_arg = action_match.group(1), action_match.group(2).strip()
                call_key = (tool_name, raw_arg)
                if call_key in seen_calls:
                    trace.append("OBSERVATION: Cycle detected — identical tool call already attempted.")
                    continue
                seen_calls.add(call_key)
                tool_calls += 1
                if tool_name not in self.tools:
                    trace.append(f"OBSERVATION: Unknown tool '{tool_name}'.")
                    continue
                try:
                    obs = self.tools[tool_name](raw_arg)
                except Exception as exc:
                    obs = f"Tool error: {exc}"
                trace.append(f"OBSERVATION: {obs}")
                continue

            trace.append("OBSERVATION: Malformed output; emit ACTION: tool(arg) or FINAL: answer.")

        return AgentResult("MAX_STEPS_EXCEEDED", None, self.config.max_steps, tool_calls, verifier_rejections, trace)


if __name__ == "__main__":
    mock = ScriptedMockLLM(
        responses=[
            "THOUGHT: Compute 0.85**10 to check open-loop reliability.\nACTION: calculator(0.85 ** 10)",
            "THOUGHT: I will round to 4 decimal places.\nFINAL: 0.197",
            "THOUGHT: Verifier requested 4 decimal places.\nFINAL: 0.1969",
        ]
    )

    def four_decimal_verifier(ans: str) -> VerifierVerdict:
        if ans == "0.1969":
            return VerifierVerdict(True, "Matches expected 4-decimal rounding.")
        return VerifierVerdict(False, "Expected exact 4-decimal value 0.1969.")

    agent = MinimalAgent(llm=mock)
    res = agent.run("Compute 0.85^10 rounded to 4 decimal places.", verifier=four_decimal_verifier)
    print(f"Status={res.status} Answer={res.answer} Steps={res.steps} Rejections={res.verifier_rejections}")
