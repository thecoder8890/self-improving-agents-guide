# 04 — Verification Algorithms

## 1. Math-Shepherd Automatic PRM Labeling [8]

```text
Algorithm 1: Math-Shepherd Soft Estimation
Input:  problem p, ground truth a*, solution steps [s_1..s_K], completer pi, rollouts N
Output: step labels [y_1..y_K]

1.  for i = 1 to K do
2.      prefix <- concat(p, s_1, ..., s_i)
3.      hits <- 0
4.      for j = 1 to N do
5.          completion <- pi.sample_to_end(prefix)
6.          if extract_answer(completion) == a* then
7.              hits <- hits + 1
8.      y_i <- hits / N
9.  return [y_1, ..., y_K]
```

- **Complexity:** $O(K \cdot N)$ completions per training solution—expensive offline, **zero** extra cost at test time once the PRM is trained.
- **Failure Mode:** If the completer $\pi$ is too weak, valid early steps receive $y_i = 0$ (false negatives). If $\pi$ is much stronger than the generator, it can recover from a subtle mistake in $s_i$, producing false positives.

## 2. Weak-Verifier Log-Odds Ensemble & Distillation [5]

1. Run $M$ diverse weak verifiers on candidate pool $\{y^{(1)}, \dots, y^{(N)}\}$ for each training prompt.
2. Estimate verifier reliability weights $w_m$ via weak supervision (e.g., Dawid-Skene / label-model EM) without requiring ground-truth labels on all candidates.
3. Compute calibrated ensemble score $\hat{s}(x, y^{(i)}) = \sigma(\sum_m w_m \tilde{v}_m(x, y^{(i)}))$.
4. Distill $(x, y^{(i)}) \mapsto \hat{s}(x, y^{(i)})$ into a single compact cross-encoder (e.g., 400M parameters) for low-latency production serving.
