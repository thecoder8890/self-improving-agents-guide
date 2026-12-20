# 11 — Interview Questions

### Q1: When would you choose an AlphaEvolve-style evolutionary loop over RL fine-tuning (GRPO)?
**Strong Answer:** Use AlphaEvolve when you want a **single reusable, interpretable, verifiable artifact** (a fast kernel, scheduling heuristic, or mathematical construction) that executes without LLM latency at production runtime, and you have a deterministic evaluator. Use GRPO when you want a general-purpose neural policy to solve unseen prompts online at inference time.

### Q2: How do you design an evaluation cascade to prevent evolutionary reward hacking?
**Strong Answer:** Combine (1) strict sandbox isolation (no filesystem/network/import access to test harnesses), (2) fast sanity/property tests on randomized inputs, (3) held-out hidden test distributions never shown in prompts, and (4) invariant checks (e.g., verifying that a bin-packing output contains a valid permutation of all input items without exceeding capacity).
