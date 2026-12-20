# Homework 1: Test-Time Compute Scaling & Robust Verification

**Aligned Modules:** Modules 01–03 | **Estimated Time:** 6–8 hours | **Dependencies:** Standard library Python (`implementations/verifier-agent/`)

## Problem 1: Unbiased `pass@k` vs. Naive Estimator (25 pts)
1. Prove why the naive estimator $1 - (1 - c/n)^k$ is biased upward when $c$ is small.
2. Using `implementations/verifier-agent/verifier_agent.py`, compute `pass@1`, `pass@4`, and `pass@8` for $n = 20, c = 2$.
3. Explain the **Generation-Verification Gap** [5] and calculate how large it is if `pass@1 = 0.25`, `pass@16 = 0.85`, and Best-of-16 ORM achieves `0.55`.

## Problem 2: ORM vs. PRM Step-Level Aggregation (35 pts)
1. Compare `min` vs. `prod` aggregation for Process Reward Models (PRM) [7]. On a 10-step trace where 9 steps score `0.95` and 1 step scores `0.20`, compute both scores.
2. Explain how **Math-Shepherd** [8] removes the need for human step labels via Monte Carlo rollouts, and state its main computational trade-off.

## Problem 3: Coding Lab — Weaver Weak-Verifier Ensembling (40 pts)
Extend `implementations/verifier-agent/verifier_agent.py` to implement an automated weight estimator (estimating verifier reliability from agreement rates without ground-truth labels) and write 3 `unittest` cases verifying that weighted Weaver aggregation beats unweighted majority vote when 2 verifiers are noisy (55% accuracy) and 1 verifier is strong (90% accuracy).
