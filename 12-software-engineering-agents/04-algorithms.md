# 04 — Algorithms

## Algorithm: CodeMonkeys Cross-Test Patch Selection
```text
Input: Repo R, Issue description I, parallel width K, serial turns T
1. Files <- RankRelevantFiles(R, I)
2. In parallel for k = 1..K:
     (patch_k, test_k) <- IterativeEditTestLoop(R, Files, I, max_turns=T)
3. Filter tests: keep only valid tests T_valid that FAIL on base repo R
4. Build pass matrix M[i, j] = RunTest(Apply(R, patch_i), test_j)
5. Select patch* = argmax_i sum_{j in T_valid} M[i, j]  (tie-break by cluster size / model score)
Return patch*
```

### Failure Modes
- **Weak/tautological generated tests:** A generated test that passes even on the unpatched repo gives zero signal; filtering to tests that *fail* on the base commit is mandatory.
- **Reward hacking in KernelBench:** A kernel that returns cached outputs, skips precision checks, or calls `torch.matmul` internally instead of writing a real kernel must be caught by randomized input testing and static/profiler inspection.
