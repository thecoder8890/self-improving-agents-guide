from __future__ import annotations

from dataclasses import dataclass
from typing import List, Tuple
import math


@dataclass(frozen=True)
class Rollout:
    prompt_id: str
    trace: str
    reward: float
    ratio: float = 1.0


def grpo_group_advantages(rewards: List[float], eps: float = 1e-8) -> List[float]:
    if not rewards:
        return []
    mean_r = sum(rewards) / len(rewards)
    var_r = sum((r - mean_r) ** 2 for r in rewards) / len(rewards)
    std_r = math.sqrt(var_r)
    if std_r < eps:
        return [0.0 for _ in rewards]
    return [round((r - mean_r) / (std_r + eps), 6) for r in rewards]


def dapo_dynamic_filter(groups: List[List[Rollout]]) -> List[List[Rollout]]:
    '''Keep only groups with non-zero reward variance (neither all-0 nor all-1).'''
    kept: List[List[Rollout]] = []
    for g in groups:
        rews = {r.reward for r in g}
        if len(rews) > 1:
            kept.append(g)
    return kept


def dapo_clipped_surrogate(ratio: float, advantage: float, eps_low: float = 0.20, eps_high: float = 0.28) -> float:
    unclipped = ratio * advantage
    clipped = max(1.0 - eps_low, min(1.0 + eps_high, ratio)) * advantage
    return round(min(unclipped, clipped), 6)
