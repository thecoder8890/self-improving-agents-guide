# 09 — Limitations & Open Challenges

1. **Verifiable Reward Dependency:** GRPO/DAPO shine when crisp programmatic rewards exist; applying them to subjective writing still reintroduces RM hacking.
2. **Dynamic Sampling Compute Overhead:** Late in training, as accuracy approaches 95%, many prompts yield `all 1s` and must be discarded, increasing rollout generation cost.
3. **Rollout–Training Synchronization Bottleneck:** Generating long 8k–32k CoT rollouts dominates wall-clock RL step time, driving asynchronous RL serving architectures.
