"""Offline simulation of STaR (Self-Taught Reasoner) with and without rationalization."""

from __future__ import annotations

import random
from dataclasses import dataclass


@dataclass
class STaRHistory:
    accuracies: list[float]
    dataset_sizes: list[int]


def simulate_star(
    n_problems: int = 200,
    iterations: int = 5,
    initial_acc: float = 0.20,
    use_rationalization: bool = True,
    rationalization_rate: float = 0.45,
    seed: int = 42,
) -> STaRHistory:
    rng = random.Random(seed)
    acc = initial_acc
    accuracies: list[float] = []
    sizes: list[int] = []

    for _ in range(iterations):
        solved = 0
        rationalized = 0
        for _ in range(n_problems):
            if rng.random() < acc:
                solved += 1
            elif use_rationalization and rng.random() < rationalization_rate:
                rationalized += 1
        d_good = solved + rationalized
        accuracies.append(solved / n_problems)
        sizes.append(d_good)
        # Simulated SFT lift proportional to newly unlocked coverage (bounded by 0.92 ceiling)
        coverage = d_good / n_problems
        acc = min(0.92, acc + 0.35 * max(0.0, coverage - acc) + 0.04 * coverage)

    return STaRHistory(accuracies=accuracies, dataset_sizes=sizes)


if __name__ == "__main__":
    no_rat = simulate_star(use_rationalization=False, seed=42)
    with_rat = simulate_star(use_rationalization=True, seed=42)
    print("Without rationalization acc:", [round(a, 3) for a in no_rat.accuracies])
    print("With rationalization acc:   ", [round(a, 3) for a in with_rat.accuracies])
