"""Offline lab for Module 06: LATS-style UCT tree search and ADaPT recursive decomposition."""

from __future__ import annotations

import math
from collections.abc import Callable
from dataclasses import dataclass, field


@dataclass
class TreeNode:
    state: str
    parent: TreeNode | None = None
    children: list[TreeNode] = field(default_factory=list)
    visits: int = 0
    total_value: float = 0.0

    @property
    def mean_value(self) -> float:
        return self.total_value / self.visits if self.visits > 0 else 0.0


def uct_score(parent: TreeNode, child: TreeNode, exploration_w: float = 1.0) -> float:
    if child.visits == 0:
        return float("inf")
    return child.mean_value + exploration_w * math.sqrt(math.log(max(parent.visits, 1)) / child.visits)


def backpropagate(node: TreeNode, reward: float) -> None:
    curr: TreeNode | None = node
    while curr is not None:
        curr.visits += 1
        curr.total_value += reward
        curr = curr.parent


class ADaPTController:
    """Recursive as-needed task decomposition controller (Prasad et al., 2024)."""

    def __init__(
        self,
        executor: Callable[[str], bool],
        planner: Callable[[str], tuple[str, list[str]]],
        max_depth: int = 2,
    ) -> None:
        self.executor = executor
        self.planner = planner
        self.max_depth = max_depth
        self.trace: list[str] = []

    def solve(self, task: str, depth: int = 0) -> bool:
        self.trace.append(f"d={depth} TRY {task}")
        if self.executor(task):
            self.trace.append(f"d={depth} PASS {task}")
            return True
        if depth >= self.max_depth:
            self.trace.append(f"d={depth} FAIL_MAX_DEPTH {task}")
            return False

        logic, subtasks = self.planner(task)
        self.trace.append(f"d={depth} DECOMPOSE({logic}) {task} -> {subtasks}")
        if logic == "AND":
            return all(self.solve(sub, depth + 1) for sub in subtasks)
        if logic == "OR":
            return any(self.solve(sub, depth + 1) for sub in subtasks)
        raise ValueError(f"Unsupported logic: {logic}")


if __name__ == "__main__":
    root = TreeNode("root", visits=10, total_value=7.0)
    c1 = TreeNode("branch_A", parent=root, visits=8, total_value=6.4)
    c2 = TreeNode("branch_B", parent=root, visits=2, total_value=1.1)
    root.children = [c1, c2]
    print(f"UCT(A)={uct_score(root, c1):.4f} | UCT(B)={uct_score(root, c2):.4f}")

    ctrl = ADaPTController(
        executor=lambda t: t in {"fetch_data", "run_tests"},
        planner=lambda t: ("AND", ["fetch_data", "run_tests"]) if t == "ship_feature" else ("AND", []),
        max_depth=2,
    )
    print("ADaPT solved:", ctrl.solve("ship_feature"), "| Trace:", ctrl.trace)
