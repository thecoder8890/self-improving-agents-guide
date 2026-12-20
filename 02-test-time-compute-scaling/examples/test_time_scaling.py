"""Offline simulation of Test-Time Compute Scaling: pass@k, Self-Consistency, Weighted Best-of-N, and Difficulty-Aware Allocation."""

from __future__ import annotations

import math
import random
from collections import defaultdict
from dataclasses import dataclass


def unbiased_pass_at_k(n: int, c: int, k: int) -> float:
    """Numerically stable unbiased pass@k estimator (Chen et al., 2021; Brown et al., 2024)."""
    if k <= 0 or n <= 0 or k > n:
        raise ValueError(f"Invalid parameters: n={n}, c={c}, k={k}")
    if c < 0 or c > n:
        raise ValueError(f"c must be in [0, n], got c={c}, n={n}")
    if n - c < k:
        return 1.0
    prod = 1.0
    for i in range(k):
        prod *= (n - c - i) / (n - i)
    return 1.0 - prod


@dataclass(frozen=True)
class Candidate:
    answer: str
    verifier_score: float
    is_correct: bool


def majority_vote(candidates: list[Candidate]) -> str:
    """Unweighted Self-Consistency: select most frequent answer."""
    counts: dict[str, int] = defaultdict(int)
    for c in candidates:
        counts[c.answer] += 1
    return max(counts.items(), key=lambda kv: kv[1])[0]


def weighted_best_of_n(candidates: list[Candidate]) -> str:
    """Verifier-weighted Self-Consistency: sum verifier scores per unique answer."""
    scores: dict[str, float] = defaultdict(float)
    for c in candidates:
        scores[c.answer] += c.verifier_score
    return max(scores.items(), key=lambda kv: kv[1])[0]


@dataclass(frozen=True)
class SyntheticProblem:
    problem_id: str
    difficulty: str  # "easy" | "medium" | "hard"
    true_answer: str
    base_success_prob: float
    systematic_wrong_answer: str
    systematic_wrong_prob: float


def sample_candidates(
    problem: SyntheticProblem,
    n_samples: int,
    rng: random.Random,
    verifier_signal: float = 0.78,
) -> list[Candidate]:
    """Generate synthetic candidates with realistic systematic wrong modes and noisy verifier scores."""
    cands: list[Candidate] = []
    for i in range(n_samples):
        u = rng.random()
        if u < problem.base_success_prob:
            ans = problem.true_answer
            correct = True
            score = min(1.0, max(0.0, rng.gauss(verifier_signal, 0.12)))
        elif u < problem.base_success_prob + problem.systematic_wrong_prob:
            ans = problem.systematic_wrong_answer
            correct = False
            score = min(1.0, max(0.0, rng.gauss(1.0 - verifier_signal + 0.15, 0.12)))
        else:
            ans = f"wrong_{i % 5}"
            correct = False
            score = min(1.0, max(0.0, rng.gauss(1.0 - verifier_signal, 0.12)))
        cands.append(Candidate(ans, score, correct))
    return cands


class DifficultyAwareAllocator:
    """Compute-optimal style router assigning sample budget N by estimated difficulty."""

    BUDGETS = {"easy": 2, "medium": 8, "hard": 20}

    def allocate(self, difficulty: str) -> int:
        if difficulty not in self.BUDGETS:
            raise ValueError(f"Unknown difficulty: {difficulty}")
        return self.BUDGETS[difficulty]


def run_benchmark(seed: int = 42) -> dict[str, float]:
    rng = random.Random(seed)
    problems: list[SyntheticProblem] = []
    for idx in range(60):
        if idx < 20:
            problems.append(SyntheticProblem(f"E{idx}", "easy", "42", 0.80, "41", 0.10))
        elif idx < 40:
            problems.append(SyntheticProblem(f"M{idx}", "medium", "42", 0.35, "41", 0.40))
        else:
            problems.append(SyntheticProblem(f"H{idx}", "hard", "42", 0.12, "41", 0.45))

    allocator = DifficultyAwareAllocator()
    uniform_n = 10
    uniform_mv_hits = 0
    uniform_bon_hits = 0
    adaptive_bon_hits = 0
    adaptive_total_samples = 0

    for p in problems:
        u_cands = sample_candidates(p, uniform_n, rng)
        if majority_vote(u_cands) == p.true_answer:
            uniform_mv_hits += 1
        if weighted_best_of_n(u_cands) == p.true_answer:
            uniform_bon_hits += 1

        n_adapt = allocator.allocate(p.difficulty)
        adaptive_total_samples += n_adapt
        a_cands = sample_candidates(p, n_adapt, rng)
        if weighted_best_of_n(a_cands) == p.true_answer:
            adaptive_bon_hits += 1

    total = len(problems)
    return {
        "uniform_mv_acc": uniform_mv_hits / total,
        "uniform_bon_acc": uniform_bon_hits / total,
        "adaptive_bon_acc": adaptive_bon_hits / total,
        "uniform_avg_samples": float(uniform_n),
        "adaptive_avg_samples": adaptive_total_samples / total,
    }


if __name__ == "__main__":
    p5 = unbiased_pass_at_k(n=20, c=2, k=5)
    print(f"Unbiased pass@5 (n=20, c=2): {p5:.4f} (exact=0.4474)")
    stats = run_benchmark(seed=42)
    for k, v in stats.items():
        print(f"{k}: {v:.4f}" if not math.isnan(v) else f"{k}: NaN")
