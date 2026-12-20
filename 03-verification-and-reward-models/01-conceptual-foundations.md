# 01 — Conceptual Foundations: Robust Verification

## 1. Plain-Language Intuition

Factoring a 200-digit integer is computationally hard, yet multiplying two candidate factors to **verify** the answer takes microseconds. Across math, software engineering, and structured analysis, **verifying a candidate solution is fundamentally easier than generating one from scratch**—a property called *generation-verification asymmetry*.

Yet in Module 02 we saw a catch: when no compiler or formal proof checker exists, naive verifiers (majority voting or a single reward model) plateau as $N$ grows. **Robust verification** asks: how do we build verifiers that score reasoning accurately, resist exploitation, and scale cleanly with inference compute?

## 2. Taxonomy of Verifiers

| Verifier Type | Signal Source | Granularity | Strengths | Weaknesses |
|---|---|---|---|---|
| **External / Deterministic** | Compilers, unit tests, symbolic solvers, schema validators | Outcome or step | Zero hallucination; immune to prompt bias | Only available in formal/executable domains |
| **Outcome Reward Model (ORM)** [6] | Learned classifier on `(prompt, full_solution)` | Whole solution | Cheap automatic labels (check final answer) | Vulnerable to *false positives* (right answer via flawed math) |
| **Process Reward Model (PRM)** [7] | Learned classifier scoring every reasoning step | Per step ($s_1, \dots, s_K$) | Pinpoints exact error step; guides tree/beam search | Expensive to label manually (e.g., PRM800K) |
| **Auto-Annotated PRM (Math-Shepherd)** [8] | Monte Carlo rollouts from each intermediate step | Per step | No human step labels required | High rollout compute during dataset construction |
| **Weak Verifier Ensemble (Weaver)** [5] | Weak-supervision aggregation of multiple imperfect verifiers | Outcome / candidate | Shrinks generation-verification gap; distillable to 400M model | Requires diverse, weakly correlated verifiers |
| **LLM-as-a-Judge** | Prompted frontier LLM emitting rubric + verdict | Outcome or rubric | Flexible for open-ended writing/research | Position bias, verbosity bias, high latency/cost |
