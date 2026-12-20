from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Callable, Dict, List, Tuple


@dataclass(frozen=True)
class CandidateProgram:
    name: str
    fn: Callable[[int], int]
    model_score: float


def behavioral_cluster_select(
    candidates: List[CandidateProgram],
    public_tests: List[Tuple[int, int]],
    synthetic_inputs: List[int],
    beta: float = 2.0,
) -> Tuple[CandidateProgram, Dict[Tuple[int, ...], List[CandidateProgram]]]:
    survivors = [c for c in candidates if all(c.fn(x) == y for x, y in public_tests)]
    clusters: Dict[Tuple[int, ...], List[CandidateProgram]] = {}
    for cand in survivors:
        sig = tuple(cand.fn(u) for u in synthetic_inputs)
        clusters.setdefault(sig, []).append(cand)
    best_sig = max(
        clusters.keys(),
        key=lambda sig: sum(math.exp(beta * c.model_score) for c in clusters[sig]),
    )
    best_cand = max(clusters[best_sig], key=lambda c: c.model_score)
    return best_cand, clusters


CORPUS = {
    "cs329a instructors": (
        "Noise: Stanford autumn weather is mild. "
        "FACT: Stanford CS329A (Autumn 2025) is taught by Aakanksha Chowdhery and Azalia Mirhoseini. "
        "Noise: Skilling Auditorium seats students."
    ),
    "azalia mirhoseini alphaevolve": (
        "Noise: Hardware design has many stages. "
        "FACT: Azalia Mirhoseini co-leads research on self-improving AI agents and ML for systems at Stanford."
    ),
}


def reason_in_documents(query: str, raw_doc: str) -> str:
    '''Distills only FACT-bearing sentences relevant to the hop query.'''
    facts = [seg.strip() for seg in raw_doc.split(".") if "FACT:" in seg]
    return ". ".join(facts) if facts else f"No verified fact for {query}"


def run_search_o1_demo() -> List[str]:
    trace: List[str] = []
    for q in ["cs329a instructors", "azalia mirhoseini alphaevolve"]:
        distilled = reason_in_documents(q, CORPUS[q])
        trace.append(f"QUERY[{q}] -> RiD[{distilled}]")
    return trace


if __name__ == "__main__":
    # Target function: f(x) = x * x
    cands = [
        CandidateProgram("bad_linear", lambda x: 2 * x, 0.3),  # passes (0,0) and (2,4) only!
        CandidateProgram("bad_linear_2", lambda x: 2 * x, 0.35),
        CandidateProgram("true_square_a", lambda x: x * x, 0.90),
        CandidateProgram("true_square_b", lambda x: int(x ** 2), 0.85),
    ]
    winner, clusters = behavioral_cluster_select(cands, [(0, 0), (2, 4)], [3, 5, 7])
    print(f"Winner: {winner.name} | Clusters: {len(clusters)}")
    for line in run_search_o1_demo():
        print(line)
