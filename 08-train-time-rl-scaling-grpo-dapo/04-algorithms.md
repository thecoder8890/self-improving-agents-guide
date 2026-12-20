# 04 — Algorithms: GRPO & DAPO

```text
Algorithm 1: DAPO Training Step (Yu et al., 2025)
Input:  policy pi_theta, prompts Q, group size G, eps_low=0.2, eps_high=0.28, target_batch B
1.  accepted_groups <- []
2.  while len(accepted_groups) < B do
3.      q, a* <- sample_prompt(Q)
4.      rollouts <- [sample(pi_theta_old, q) for _ in range(G)]
5.      rewards <- [verify(o, a*) + overlong_penalty(o) for o in rollouts]
6.      n_correct <- sum(is_correct(o, a*) for o in rollouts)
7.      if 0 < n_correct < G then                   # Dynamic Sampling filter
8.          advantages <- (rewards - mean(rewards)) / (std(rewards) + 1e-8)
9.          accepted_groups.append((q, rollouts, advantages))
10. Compute token-level clipped surrogate loss across all tokens sum_i |o_i|
    using clip(ratio, 1 - eps_low, 1 + eps_high).
11. Backpropagate and update theta via AdamW.
```
