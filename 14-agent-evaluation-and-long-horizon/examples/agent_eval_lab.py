from __future__ import annotations

import math
from dataclasses import dataclass
from typing import List


@dataclass(frozen=True)
class TrialSummary:
    task_id: str
    trial_outcomes: List[bool]
    total_cost_usd: float


def compute_pass_at_1(trials: List[TrialSummary]) -> float:
    all_runs = [ok for t in trials for ok in t.trial_outcomes]
    return round(sum(all_runs) / len(all_runs), 4) if all_runs else 0.0


def compute_pass_pow_k(trials: List[TrialSummary]) -> float:
    if not trials:
        return 0.0
    all_ok = sum(1 for t in trials if all(t.trial_outcomes))
    return round(all_ok / len(trials), 4)


def compute_cpst(trials: List[TrialSummary]) -> float:
    total_cost = sum(t.total_cost_usd for t in trials)
    solved_runs = sum(sum(t.trial_outcomes) for t in trials)
    return round(total_cost / solved_runs, 4) if solved_runs else float("inf")


def metr_horizons(beta0: float, beta1: float) -> tuple[float, float]:
    '''Returns (H_50, H_80) in human-equivalent minutes for beta1 < 0.'''
    if beta1 >= 0:
        raise ValueError("beta1 must be negative (success decreases with task duration).")
    h50 = math.exp(-beta0 / beta1)
    h80 = math.exp((math.log(4.0) - beta0) / beta1)
    return round(h50, 2), round(h80, 2)


def trajectory_survival(step_error: float, steps: int) -> float:
    return round((1.0 - step_error) ** steps, 4)


if __name__ == "__main__":
    trials = [
        TrialSummary("t1", [True, True, True], 0.15),
        TrialSummary("t2", [True, False, True], 0.15),
        TrialSummary("t3", [True, True, True], 0.15),
        TrialSummary("t4", [False, False, True], 0.15),
    ]
    print(f"pass@1={compute_pass_at_1(trials)} | pass^3={compute_pass_pow_k(trials)} | CPST=${compute_cpst(trials)}")
    h50, h80 = metr_horizons(beta0=4.0, beta1=-1.0)
    print(f"METR Horizons: H_50={h50} min, H_80={h80} min")
    print(f"50-step survival at 2% step error: {trajectory_survival(0.02, 50)}")
