"""Offline lab for Module 03: PRM aggregation, Math-Shepherd MC annotation, and Weaver-style weak-verifier ensembling."""

from __future__ import annotations

import math
import random
from dataclasses import dataclass


def prm_score_product(step_probs: list[float]) -> float:
    if not step_probs:
        raise ValueError("step_probs must be non-empty")
    prod = 1.0
    for p in step_probs:
        if not 0.0 <= p <= 1.0:
            raise ValueError(f"Step probability out of [0, 1]: {p}")
        prod *= p
    return prod


def prm_score_min(step_probs: list[float]) -> float:
    if not step_probs:
        raise ValueError("step_probs must be non-empty")
    return min(step_probs)


def math_shepherd_estimate(rollout_answers: list[str], ground_truth: str) -> tuple[int, float]:
    """Return (Hard Estimation, Soft Estimation) for an intermediate reasoning step."""
    if not rollout_answers:
        raise ValueError("rollout_answers must be non-empty")
    hits = sum(1 for ans in rollout_answers if ans == ground_truth)
    hard = 1 if hits > 0 else 0
    soft = hits / len(rollout_answers)
    return hard, soft


@dataclass(frozen=True)
class WeakVerifierEnsemble:
    """Conditionally independent log-odds ensemble over M weak binary verifiers."""

    accuracies: list[float]
    prior: float = 0.5

    def __post_init__(self) -> None:
        if not self.accuracies:
            raise ValueError("Must provide at least one verifier accuracy")
        for acc in self.accuracies:
            if not 0.5 < acc < 1.0:
                raise ValueError(f"Verifier accuracy must lie in (0.5, 1.0), got {acc}")

    def posterior_prob(self, votes: list[int]) -> float:
        if len(votes) != len(self.accuracies):
            raise ValueError("Vote count must match verifier count")
        log_odds = math.log(self.prior / (1.0 - self.prior))
        for vote, acc in zip(votes, self.accuracies, strict=True):
            sign = 1.0 if vote == 1 else -1.0
            log_odds += sign * math.log(acc / (1.0 - acc))
        return 1.0 / (1.0 + math.exp(-log_odds))

    def predict(self, votes: list[int], threshold: float = 0.5) -> int:
        return 1 if self.posterior_prob(votes) >= threshold else 0


def simulate_weaver_ensemble(
    accuracies: list[float], n_trials: int = 2000, seed: int = 42
) -> dict[str, float]:
    rng = random.Random(seed)
    ensemble = WeakVerifierEnsemble(accuracies=accuracies)
    indiv_hits = [0] * len(accuracies)
    ens_hits = 0

    for _ in range(n_trials):
        true_y = rng.randint(0, 1)
        votes: list[int] = []
        for idx, acc in enumerate(accuracies):
            v = true_y if rng.random() < acc else (1 - true_y)
            votes.append(v)
            if v == true_y:
                indiv_hits[idx] += 1
        if ensemble.predict(votes) == true_y:
            ens_hits += 1

    out = {f"verifier_{i}_acc": hits / n_trials for i, hits in enumerate(indiv_hits)}
    out["ensemble_acc"] = ens_hits / n_trials
    return out


if __name__ == "__main__":
    print("PRM Product (clean):", round(prm_score_product([0.95, 0.90, 0.92]), 4))
    print("PRM Product (flawed step 2):", round(prm_score_product([0.98, 0.15, 0.95]), 4))
    he, se = math_shepherd_estimate(["42", "41", "42", "40", "42", "39", "42", "41"], "42")
    print(f"Math-Shepherd HE={he}, SE={se:.3f}")
    stats = simulate_weaver_ensemble([0.75, 0.70, 0.65, 0.68, 0.72], n_trials=2000, seed=42)
    for k, v in stats.items():
        print(f"{k}: {v:.4f}")
