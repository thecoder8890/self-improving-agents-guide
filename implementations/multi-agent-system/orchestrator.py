from __future__ import annotations

from dataclasses import dataclass, field
from typing import Callable, Dict, List, Tuple


@dataclass(frozen=True)
class SubTask:
    subtask_id: str
    role: str
    instruction: str


@dataclass
class MultiAgentReport:
    goal: str
    subtask_outputs: Dict[str, str] = field(default_factory=dict)
    critic_approved: bool = False
    rounds: int = 0
    final_synthesis: str = ""


class MultiAgentOrchestrator:
    def __init__(
        self,
        planner: Callable[[str], List[SubTask]],
        workers: Dict[str, Callable[[SubTask, str], str]],
        critic: Callable[[Dict[str, str]], Tuple[bool, str]],
        max_rounds: int = 3,
    ) -> None:
        self.planner = planner
        self.workers = workers
        self.critic = critic
        self.max_rounds = max_rounds

    def execute(self, goal: str) -> MultiAgentReport:
        plan = self.planner(goal)
        report = MultiAgentReport(goal=goal)
        feedback = ""
        for r in range(1, self.max_rounds + 1):
            report.rounds = r
            for st in plan:
                worker = self.workers[st.role]
                report.subtask_outputs[st.subtask_id] = worker(st, feedback)
            approved, feedback = self.critic(report.subtask_outputs)
            if approved:
                report.critic_approved = True
                report.final_synthesis = " | ".join(
                    f"{k}: {v}" for k, v in report.subtask_outputs.items()
                )
                return report
        report.final_synthesis = "UNAPPROVED: " + feedback
        return report
