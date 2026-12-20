from __future__ import annotations

from dataclasses import dataclass, field
from typing import Callable, Dict, List, Protocol


class ModelBackend(Protocol):
    def generate(self, prompt: str) -> str: ...


@dataclass(frozen=True)
class AgentStep:
    step: int
    thought: str
    action: str
    observation: str


@dataclass
class AgentResult:
    final_answer: str
    steps: List[AgentStep] = field(default_factory=list)
    terminated_reason: str = "COMPLETED"


class DeterministicMockLLM:
    def __init__(self, plan: List[str]) -> None:
        self._plan = list(plan)
        self._idx = 0

    def generate(self, prompt: str) -> str:
        if self._idx < len(self._plan):
            out = self._plan[self._idx]
            self._idx += 1
            return out
        return "FINAL: Unable to complete within scripted plan."


class BasicAgent:
    def __init__(self, model: ModelBackend, tools: Dict[str, Callable[[str], str]], max_steps: int = 5) -> None:
        self.model = model
        self.tools = tools
        self.max_steps = max_steps

    def run(self, task: str) -> AgentResult:
        history: List[AgentStep] = []
        prompt = f"TASK: {task}\n"
        for step in range(1, self.max_steps + 1):
            out = self.model.generate(prompt).strip()
            if out.startswith("FINAL:"):
                return AgentResult(out.replace("FINAL:", "", 1).strip(), history, "COMPLETED")
            if out.startswith("CALL:"):
                body = out.replace("CALL:", "", 1).strip()
                tool_name, _, arg = body.partition("(")
                arg = arg.rstrip(")")
                tool_fn = self.tools.get(tool_name.strip())
                obs = tool_fn(arg) if tool_fn else f"ERROR: unknown tool {tool_name}"
                history.append(AgentStep(step, f"Invoke {tool_name}", body, obs))
                prompt += f"STEP {step}: {body} -> {obs}\n"
            else:
                history.append(AgentStep(step, out, "NONE", ""))
                prompt += f"STEP {step}: {out}\n"
        return AgentResult("", history, "MAX_STEPS_EXCEEDED")
