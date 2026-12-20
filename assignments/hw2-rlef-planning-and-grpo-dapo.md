# Homework 2: RLEF, Multi-Step Planning & GRPO/DAPO RL Scaling

**Aligned Modules:** Modules 04–08 | **Estimated Time:** 8–10 hours

## Problem 1: RLEF Loss Masking (25 pts)
Explain mathematically why environment observation tokens (compiler tracebacks, tool JSON outputs) **must** be masked ($m_t = 0$) in multi-turn RLEF [10]. What failure mode occurs if they are left unmasked?

## Problem 2: ADaPT vs. LATS Tree Search (25 pts)
Given a benchmark where 70% of tasks are solvable in 1 step and 30% require 3-step decomposition, compare total LLM calls for upfront static decomposition vs. **ADaPT** [15] as-needed decomposition.

## Problem 3: GRPO & DAPO Derivation + Simulation (50 pts)
1. Compute GRPO group advantages $\hat{A}_i$ for rewards `[1, 1, 0, 0]` and `[1, 1, 1, 1]`.
2. Show numerically why **DAPO's Dynamic Sampling** [19] filters out the second group.
3. Explain why **DAPO's Token-Level Policy Gradient Loss** eliminates length bias compared to GRPO's sample-level averaging when wrong rollouts are $5\times$ longer than correct rollouts.
4. Implement a unit-tested comparison in Python using `implementations/self-improving-agent/self_improver.py`.
