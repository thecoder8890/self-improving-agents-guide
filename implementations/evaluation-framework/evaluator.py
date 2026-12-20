from __future__ import annotations

from dataclasses import dataclass
from typing import Callable, Dict, List
import math


@dataclass(frozen=True)
class EvalTask:
    task_id: str
    prompt: str
    expected: str
    human_minutes: float


@dataclass(frozen=True)
class RunMetric:
    task_id: str
    passed: bool
    cost_usd: float
    latency_ms: float


class BenchmarkEvaluator:
    def evaluate(
        self,
        tasks: List[EvalTask],
        agent_fn: Callable[[str], tuple[str, float, float]],
        trials_per_task: int = 3,
    ) -> Dict[str, float]:
        runs: List[RunMetric] = []
        per_task_all_ok = 0
        for t in tasks:
            task_ok = True
            for _ in range(trials_per_task):
                ans, cost, lat = agent_fn(t.prompt)
                ok = ans.strip() == t.expected.strip()
                runs.append(RunMetric(t.task_id, ok, cost, lat))
                task_ok = task_ok and ok
            per_task_all_ok += int(task_ok)

        total_runs = len(runs)
        solved = sum(1 for r in runs if r.passed)
        total_cost = sum(r.cost_usd for r in runs)
        latencies = sorted(r.latency_ms for r in runs)
        p95_idx = min(len(latencies) - 1, int(math.ceil(0.95 * len(latencies))) - 1) if latencies else 0

        return {
            "pass_at_1": round(solved / total_runs, 4) if total_runs else 0.0,
            "pass_pow_k": round(per_task_all_ok / len(tasks), 4) if tasks else 0.0,
            "cpst_usd": round(total_cost / solved, 4) if solved else float("inf"),
            "p95_latency_ms": round(latencies[p95_idx], 2) if latencies else 0.0,
        }
