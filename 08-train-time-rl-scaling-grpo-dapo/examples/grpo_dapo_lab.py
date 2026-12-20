"""Offline lab for Module 08: GRPO group-relative advantages, unbiased KL, and DAPO Clip-Higher + Token-Level Loss."""

from __future__ import annotations

import math
from dataclasses import dataclass


def grpo_group_advantages(rewards: list[float], eps: float = 1e-8) -> list[float]:
    """Compute critic-free GRPO group-relative normalized advantages."""
    if not rewards:
        raise ValueError("rewards must be non-empty")
    mean = sum(rewards) / len(rewards)
    var = sum((r - mean) ** 2 for r in rewards) / len(rewards)
    std = math.sqrt(var)
    if std < eps:
        return [0.0 for _ in rewards]
    return [(r - mean) / (std + eps) for r in rewards]


def schulman_kl_estimator(pi_theta: float, pi_ref: float) -> float:
    """Unbiased, non-negative KL estimator: rho - log(rho) - 1, where rho = pi_ref / pi_theta."""
    if pi_theta <= 0.0 or pi_ref <= 0.0:
        raise ValueError("Probabilities must be strictly positive")
    rho = pi_ref / pi_theta
    return rho - math.log(rho) - 1.0


def dapo_dynamic_sampling_keep(correct_flags: list[bool]) -> bool:
    """Keep group iff 0 < num_correct < G (non-zero advantage variance)."""
    n_correct = sum(1 for c in correct_flags if c)
    return 0 < n_correct < len(correct_flags)


@dataclass(frozen=True)
class RolloutTokens:
    ratios: list[float]
    advantage: float


def dapo_token_level_objective(
    rollouts: list[RolloutTokens],
    eps_low: float = 0.20,
    eps_high: float = 0.28,
) -> float:
    """Compute DAPO token-level clipped surrogate objective (higher is better)."""
    total_tokens = sum(len(r.ratios) for r in rollouts)
    if total_tokens == 0:
        raise ValueError("Total tokens must be > 0")
    total_obj = 0.0
    for r in rollouts:
        for ratio in r.ratios:
            clipped = min(max(ratio, 1.0 - eps_low), 1.0 + eps_high)
            total_obj += min(ratio * r.advantage, clipped * r.advantage)
    return total_obj / total_tokens


def grpo_sample_level_objective(
    rollouts: list[RolloutTokens],
    eps: float = 0.20,
) -> float:
    """Compute vanilla GRPO sample-level clipped surrogate objective."""
    if not rollouts:
        raise ValueError("rollouts must be non-empty")
    per_sample = []
    for r in rollouts:
        s = 0.0
        for ratio in r.ratios:
            clipped = min(max(ratio, 1.0 - eps), 1.0 + eps)
            s += min(ratio * r.advantage, clipped * r.advantage)
        per_sample.append(s / max(len(r.ratios), 1))
    return sum(per_sample) / len(per_sample)


if __name__ == "__main__":
    adv = grpo_group_advantages([1.0, 0.0, 1.0, 0.0])
    print("GRPO advantages [1,0,1,0]:", [round(a, 4) for a in adv])
    print("Schulman KL (pi=0.8, ref=0.4):", round(schulman_kl_estimator(0.8, 0.4), 4))
    r_short_pos = RolloutTokens(ratios=[1.25] * 10, advantage=+1.0)
    r_long_neg = RolloutTokens(ratios=[1.00] * 100, advantage=-1.0)
    print("GRPO sample-level obj:", round(grpo_sample_level_objective([r_short_pos, r_long_neg]), 4))
    print("DAPO token-level obj: ", round(dapo_token_level_objective([r_short_pos, r_long_neg]), 4))
