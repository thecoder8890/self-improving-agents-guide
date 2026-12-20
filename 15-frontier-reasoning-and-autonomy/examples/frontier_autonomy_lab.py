from __future__ import annotations

import heapq
from typing import List, Optional, Tuple


# Toy symbolic proof environment: transform start integer to target integer using formal rules
RULES = {
    "add_3": lambda x: x + 3,
    "mul_2": lambda x: x * 2,
    "sub_1": lambda x: x - 1,
}


def formal_verifier_step(state: int, tactic: str) -> Tuple[bool, int]:
    if tactic not in RULES:
        return False, state
    nxt = RULES[tactic](state)
    if nxt < 0 or nxt > 100:
        return False, state
    return True, nxt


def neural_tactic_proposer(state: int, target: int) -> List[Tuple[str, float]]:
    '''Deterministic heuristic policy scoring tactics by closeness to target.'''
    scored: List[Tuple[str, float]] = []
    for name, fn in RULES.items():
        nxt = fn(state)
        dist = abs(target - nxt)
        scored.append((name, -0.1 * dist))
    scored.sort(key=lambda x: x[1], reverse=True)
    return scored


def neuro_symbolic_search(start: int, target: int, max_steps: int = 50) -> Optional[List[str]]:
    # Min-heap on (-priority, depth, state, path)
    pq: List[Tuple[float, int, int, List[str]]] = [(0.0, 0, start, [])]
    visited = {start}
    for _ in range(max_steps):
        if not pq:
            return None
        neg_score, depth, state, path = heapq.heappop(pq)
        if state == target:
            return path
        for tactic, logp in neural_tactic_proposer(state, target):
            ok, nxt = formal_verifier_step(state, tactic)
            if ok and nxt not in visited:
                visited.add(nxt)
                heapq.heappush(pq, (neg_score - logp + 0.5, depth + 1, nxt, path + [tactic]))
    return None


if __name__ == "__main__":
    proof = neuro_symbolic_search(start=1, target=13)
    print(f"Verified proof 1 -> 13: {proof}")
