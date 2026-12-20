from __future__ import annotations

from dataclasses import dataclass
from typing import Callable, Dict, List, Tuple


@dataclass(frozen=True)
class KernelRecord:
    name: str
    correct: bool
    baseline_ms: float
    kernel_ms: float

    @property
    def speedup(self) -> float:
        return self.baseline_ms / self.kernel_ms


def fast_p(records: List[KernelRecord], p: float) -> float:
    if not records:
        return 0.0
    hits = sum(1 for r in records if r.correct and r.speedup > p)
    return round(hits / len(records), 4)


def select_patch_codemonkeys(
    base_fn: Callable[[List[int]], int],
    patches: Dict[str, Callable[[List[int]], int]],
    generated_tests: Dict[str, Callable[[Callable[[List[int]], int]], bool]],
) -> Tuple[str, List[str], Dict[str, int]]:
    # Keep only tests that FAIL on the buggy base implementation
    valid_tests = {name: fn for name, fn in generated_tests.items() if not fn(base_fn)}
    scores: Dict[str, int] = {}
    for pname, pfn in patches.items():
        scores[pname] = sum(1 for tfn in valid_tests.values() if tfn(pfn))
    winner = max(scores.keys(), key=lambda k: scores[k])
    return winner, list(valid_tests.keys()), scores


if __name__ == "__main__":
    # Buggy base_fn fails on negative numbers (uses 0 as initial max)
    base_max = lambda xs: max([0] + xs)
    patches = {
        "patch_partial": lambda xs: max(xs) if xs else 0,
        "patch_hardcode": lambda xs: -1 if xs == [-5, -1] else max([0] + xs),
        "patch_buggy": lambda xs: xs[0] if xs else 0,
    }
    tests = {
        "t_weak_positive": lambda fn: fn([1, 5, 3]) == 5,  # passes on base -> filtered out!
        "t_negatives": lambda fn: fn([-5, -1]) == -1,
        "t_all_neg_2": lambda fn: fn([-10, -2, -8]) == -2,
    }
    winner, valid_t, scores = select_patch_codemonkeys(base_max, patches, tests)
    print(f"Valid tests: {valid_t} | Scores: {scores} | Winner: {winner}")

    kernels = [
        KernelRecord("k1", True, 10.0, 5.0),
        KernelRecord("k2", True, 10.0, 12.0),
        KernelRecord("k3", False, 10.0, 2.0),
        KernelRecord("k4", True, 10.0, 4.0),
    ]
    print(f"fast_0={fast_p(kernels, 0.0)} fast_1={fast_p(kernels, 1.0)} fast_2={fast_p(kernels, 2.0)}")
