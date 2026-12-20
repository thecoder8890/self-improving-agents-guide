from __future__ import annotations

from dataclasses import dataclass
from typing import Callable, List, Tuple


SEED_CODE = '''
def pack_bins(items, capacity):
    bins = []
    for item in items:
        placed = False
        for b in bins:
            if sum(b) + item <= capacity:
                b.append(item)
                placed = True
                break
        if not placed:
            bins.append([item])
    return bins
'''

DIFF_FFD = (
    "    for item in items:",
    "    for item in sorted(items, reverse=True):",
)

DIFF_BFD = (
    '''        for b in bins:
            if sum(b) + item <= capacity:
                b.append(item)
                placed = True
                break''',
    '''        best_idx = -1
        best_rem = capacity + 1
        for idx, b in enumerate(bins):
            rem = capacity - (sum(b) + item)
            if 0 <= rem < best_rem:
                best_rem = rem
                best_idx = idx
        if best_idx != -1:
            bins[best_idx].append(item)
            placed = True''',
)


def apply_diff(code: str, search: str, replace: str) -> str:
    if search not in code:
        raise ValueError("SEARCH block not found in parent program.")
    return code.replace(search, replace, 1)


def compile_pack_fn(code: str) -> Callable[[List[int], int], List[List[int]]]:
    ns: dict = {}
    exec(code, {"__builtins__": {"sum": sum, "sorted": sorted, "enumerate": enumerate, "len": len}}, ns)
    return ns["pack_bins"]


@dataclass(frozen=True)
class EvalResult:
    valid: bool
    total_bins: int
    fitness: float


def evaluate_cascade(code: str, instances: List[Tuple[List[int], int]]) -> EvalResult:
    # Stage 1: compile & invariant check on first instance
    try:
        fn = compile_pack_fn(code)
    except Exception:
        return EvalResult(False, 999999, float("-inf"))

    total_bins = 0
    for items, cap in instances:
        bins = fn(list(items), cap)
        flat = [x for b in bins for x in b]
        if sorted(flat) != sorted(items):
            return EvalResult(False, 999999, float("-inf"))
        if any(sum(b) > cap for b in bins):
            return EvalResult(False, 999999, float("-inf"))
        total_bins += len(bins)
    return EvalResult(True, total_bins, -float(total_bins))


def run_evolution() -> List[Tuple[str, EvalResult]]:
    instances = [
        ([4, 8, 1, 4, 2, 1, 6, 3, 7, 5, 2, 6], 10),
        ([3, 3, 4, 4, 6, 6, 7, 7, 2, 8], 10),
        ([5, 4, 4, 3, 3, 3, 2, 2, 2, 2], 10),
    ]
    p0 = SEED_CODE
    p1 = apply_diff(p0, *DIFF_FFD)
    p2 = apply_diff(p1, *DIFF_BFD)
    return [
        ("Seed_FirstFit", evaluate_cascade(p0, instances)),
        ("Gen1_FirstFitDecreasing", evaluate_cascade(p1, instances)),
        ("Gen2_BestFitDecreasing", evaluate_cascade(p2, instances)),
    ]


if __name__ == "__main__":
    for name, res in run_evolution():
        print(f"{name}: valid={res.valid}, total_bins={res.total_bins}, fitness={res.fitness}")
