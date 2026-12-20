# 12 — Summary & Cheatsheet (Module 05)

- **SL-CAI:** `Draft -> Critique(principle) -> Revise -> SFT on (prompt, final_revision)` [11].
- **RL-CAI / RLAIF:** `Sample pair -> AI CoT Judge(sampled principle) -> Soft Bradley-Terry PM -> PPO + KL` [11].
- **Soft Preference Loss:** $\mathcal{L} = -[p \log \hat{p} + (1-p)\log(1-\hat{p})]$, gradient $\hat{p} - p$.
- **Debiasing Rule:** Always swap `(A, B)` and average to neutralize position bias.

Next: [Module 06: Multi-Step Reasoning & Planning](../06-multi-step-reasoning-and-planning/README.md).
