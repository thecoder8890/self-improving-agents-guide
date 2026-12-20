from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List, Tuple
import random


@dataclass(frozen=True)
class AgentArch:
    name: str
    num_samples: int
    uses_verifier: bool
    uses_critique: bool
    hypothesis: str

    def niche(self) -> Tuple[str, bool]:
        budget_bin = "low" if self.num_samples <= 2 else "high"
        return (budget_bin, self.uses_verifier)


def evaluate_arch(arch: AgentArch, tasks: List[int], seed: int = 42) -> float:
    '''Deterministic offline evaluator simulating accuracy gains from voting, critique, and verification.'''
    rng = random.Random(seed)
    correct = 0
    for difficulty in tasks:
        base_p = max(0.20, 0.85 - 0.12 * difficulty)
        if arch.uses_critique:
            base_p = min(0.95, base_p + 0.10)
        # Sample N independent attempts
        attempts = [rng.random() < base_p for _ in range(arch.num_samples)]
        if arch.uses_verifier:
            # Verifier picks a correct attempt with 85% reliability if at least one exists
            solved = any(attempts) and (rng.random() < 0.85 or all(attempts))
        else:
            # Majority vote
            solved = sum(attempts) > len(attempts) / 2.0
        correct += int(solved)
    return round(correct / len(tasks), 4)


class MAPElitesArchive:
    def __init__(self) -> None:
        self.grid: Dict[Tuple[str, bool], Tuple[AgentArch, float]] = {}

    def add(self, arch: AgentArch, fitness: float) -> bool:
        cell = arch.niche()
        if cell not in self.grid or fitness > self.grid[cell][1]:
            self.grid[cell] = (arch, fitness)
            return True
        return False

    def qd_score(self) -> float:
        return round(sum(score for _, score in self.grid.values()), 4)

    def best(self) -> Tuple[AgentArch, float]:
        return max(self.grid.values(), key=lambda x: x[1])


def run_meta_agent_search(tasks: List[int]) -> Tuple[MAPElitesArchive, List[float]]:
    archive = MAPElitesArchive()
    candidates = [
        AgentArch("CoT_Baseline", num_samples=1, uses_verifier=False, uses_critique=False, hypothesis="Single-pass reasoning"),
        AgentArch("SelfConsistency_3", num_samples=3, uses_verifier=False, uses_critique=False, hypothesis="Majority vote over 3 samples"),
        AgentArch("Reflexion_Single", num_samples=1, uses_verifier=True, uses_critique=True, hypothesis="Critique + verify single trace"),
        AgentArch("ADAS_VoteVerify", num_samples=5, uses_verifier=True, uses_critique=True, hypothesis="Combine critique with verified best-of-5"),
    ]
    qd_history: List[float] = []
    for cand in candidates:
        score = evaluate_arch(cand, tasks, seed=7)
        archive.add(cand, score)
        qd_history.append(archive.qd_score())
    return archive, qd_history


if __name__ == "__main__":
    val_tasks = [1, 2, 3, 4, 5] * 20
    archive, history = run_meta_agent_search(val_tasks)
    best_arch, best_score = archive.best()
    print(f"QD-Score progression: {history}")
    print(f"Best discovered arch: {best_arch.name} (fitness={best_score}, niches_filled={len(archive.grid)})")
