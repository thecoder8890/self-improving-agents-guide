# 04 — Algorithms

## Algorithm: Horizon & Reliability Evaluation Harness
```text
Input: Agent A, benchmark tasks {(x_i, human_time_i, verifier_i)}, repeats R
1. For each task i and trial r = 1..R:
     (output, tokens, latency, cost) <- RunAgent(A, x_i)
     ok[i, r] <- verifier_i(output)
2. Compute:
     - pass@1 = mean(ok)
     - pass^R = mean_i(all(ok[i, :]))
     - CPST   = sum(cost) / max(1, sum(ok))
3. Fit logistic curve P(ok | log(human_time)) -> estimate H_50 and H_80
4. Report metrics + Pareto chart (Accuracy vs. CPST)
```
