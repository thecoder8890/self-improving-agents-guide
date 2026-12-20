# 01 — Conceptual Foundations: GRPO & DAPO

## 1. Plain-Language Intuition

Standard **PPO** requires holding **four** huge models in GPU memory: the trainable Policy ($\pi_\theta$), the frozen Reference ($\pi_{\text{ref}}$), the Reward Model, and a trainable **Critic/Value network** ($V_\psi$) of the same size as the policy. Furthermore, in math/code reasoning where rewards arrive only at the very last token, training an accurate token-by-token critic is noisy and unstable.

**GRPO (*Group Relative Policy Optimization*, Shao et al., 2024 [18])** deletes the critic network completely! For each question $q$, it simply samples a **group** of $G$ candidate answers $\{o_1, \dots, o_G\}$, scores each with a verifiable reward (or RM), and computes each answer's advantage relative to its group's mean and standard deviation: *"Better than the group average? Push its probability up. Worse than average? Push it down."*

When scaling GRPO to very long Chain-of-Thought reasoning, **DAPO** (*Decoupled Clip and Dynamic Sampling Policy Optimization*, Yu et al., 2025 [19]) discovered why naive GRPO stalls—**entropy collapse**, wasted all-0/all-1 groups, and length bias—and introduced four surgical algorithmic fixes.
