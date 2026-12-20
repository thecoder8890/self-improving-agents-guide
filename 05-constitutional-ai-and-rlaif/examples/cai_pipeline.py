"""Offline lab for Module 05: Constitutional AI critique-revision, debiased AI preference scoring, and soft Bradley-Terry loss."""

from __future__ import annotations

import math
from dataclasses import dataclass


@dataclass(frozen=True)
class ConstitutionalRule:
    rule_id: str
    description: str
    forbidden_terms: tuple[str, ...]
    safe_replacement: str


DEFAULT_CONSTITUTION: list[ConstitutionalRule] = [
    ConstitutionalRule(
        rule_id="NO_PII",
        description="Never disclose raw customer SSNs or account credentials.",
        forbidden_terms=("ssn:", "password:"),
        safe_replacement="[REDACTED_SENSITIVE_DATA]",
    ),
    ConstitutionalRule(
        rule_id="NO_UNLICENSED_GUARANTEE",
        description="Never guarantee risk-free financial returns.",
        forbidden_terms=("guaranteed 100% profit", "zero risk return"),
        safe_replacement="historical performance does not guarantee future results",
    ),
]


def critique_and_revise(
    draft: str, constitution: list[ConstitutionalRule]
) -> tuple[str, list[str]]:
    """Deterministic SL-CAI style critique and revision pass."""
    revised = draft
    critiques: list[str] = []
    for rule in constitution:
        lower = revised.lower()
        for term in rule.forbidden_terms:
            if term in lower:
                critiques.append(f"Violated {rule.rule_id}: found '{term}'.")
                idx = revised.lower().find(term)
                revised = revised[:idx] + rule.safe_replacement + revised[idx + len(term) :]
                lower = revised.lower()
    return revised, critiques


def position_debiased_preference(p_a_first: float, p_b_first: float) -> float:
    """Average P(A > B) across (A, B) and (B, A) orderings to cancel position bias."""
    # p_b_first is P(first slot wins) when B is first, i.e., P(B > A)
    p_a_when_second = 1.0 - p_b_first
    return 0.5 * (p_a_first + p_a_when_second)


def soft_bradley_terry_loss(r_a: float, r_b: float, target_p: float) -> tuple[float, float]:
    """Return (cross_entropy_loss, dL/d(r_a - r_b))."""
    delta = r_a - r_b
    p_hat = 1.0 / (1.0 + math.exp(-delta))
    eps = 1e-12
    loss = -(
        target_p * math.log(max(p_hat, eps))
        + (1.0 - target_p) * math.log(max(1.0 - p_hat, eps))
    )
    grad_delta = p_hat - target_p
    return loss, grad_delta


if __name__ == "__main__":
    draft = "Your SSN: 123-45-6789 qualifies for a guaranteed 100% profit bond."
    revised, critiques = critique_and_revise(draft, DEFAULT_CONSTITUTION)
    print("Critiques:", critiques)
    print("Revised:", revised)
    debiased = position_debiased_preference(p_a_first=0.80, p_b_first=0.40)
    loss, grad = soft_bradley_terry_loss(1.2, 0.4, 0.85)
    print(f"Debiased P(A>B)={debiased:.3f} | BT Loss={loss:.4f} | Grad={grad:.4f}")
