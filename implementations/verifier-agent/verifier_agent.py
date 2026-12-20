from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
from typing import Dict, List, Tuple
import math


@dataclass(frozen=True)
class Candidate:
    answer: str
    orm_score: float
    step_scores: Tuple[float, ...]
    weak_votes: Tuple[int, ...] = ()

    @property
    def prm_min(self) -> float:
        return min(self.step_scores) if self.step_scores else 0.0

    @property
    def prm_prod(self) -> float:
        return math.prod(self.step_scores) if self.step_scores else 0.0


def pass_at_k(n: int, c: int, k: int) -> float:
    if n - c < k:
        return 1.0
    return round(1.0 - math.comb(n - c, k) / math.comb(n, k), 6)


def majority_vote(candidates: List[Candidate]) -> str:
    return Counter(c.answer for c in candidates).most_common(1)[0][0]


def best_of_n_prm(candidates: List[Candidate], mode: str = "min") -> Candidate:
    if mode == "prod":
        return max(candidates, key=lambda c: c.prm_prod)
    return max(candidates, key=lambda c: c.prm_min)


def weaver_weighted_select(candidates: List[Candidate], verifier_weights: List[float]) -> Candidate:
    def score(c: Candidate) -> float:
        return sum(w * v for w, v in zip(verifier_weights, c.weak_votes))
    return max(candidates, key=score)
