from __future__ import annotations

from dataclasses import dataclass, field
from typing import Callable, Dict, List, Tuple


@dataclass(frozen=True)
class ReActTurn:
    thought: str
    action: str
    action_input: str
    observation: str
    is_error: bool = False


@dataclass
class ReActTrajectory:
    query: str
    turns: List[ReActTurn] = field(default_factory=list)
    final_answer: str = ""
    success: bool = False


class ReActAgent:
    def __init__(
        self,
        tools: Dict[str, Callable[[str], str]],
        policy: Callable[[str, List[ReActTurn]], Tuple[str, str, str]],
        max_turns: int = 6,
    ) -> None:
        self.tools = tools
        self.policy = policy
        self.max_turns = max_turns

    def run(self, query: str) -> ReActTrajectory:
        traj = ReActTrajectory(query=query)
        for _ in range(self.max_turns):
            thought, action, action_input = self.policy(query, traj.turns)
            if action == "FINISH":
                traj.final_answer = action_input
                traj.success = True
                traj.turns.append(ReActTurn(thought, action, action_input, "DONE", False))
                return traj
            fn = self.tools.get(action)
            if fn is None:
                traj.turns.append(ReActTurn(thought, action, action_input, f"Unknown tool: {action}", True))
                continue
            try:
                obs = fn(action_input)
                traj.turns.append(ReActTurn(thought, action, action_input, obs, False))
            except Exception as exc:
                traj.turns.append(ReActTurn(thought, action, action_input, f"ToolError: {exc}", True))
        return traj
