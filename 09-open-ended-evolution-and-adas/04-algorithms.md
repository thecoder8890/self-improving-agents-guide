# 04 — Algorithms

## Algorithm: Archive-Conditioned Meta Agent Search (ADAS)

### Problem Definition
Given a seed archive $\mathcal{A}_0$ of baseline agent programs, a validation set $\mathcal{D}_{\text{val}}$, a Meta Agent $M$, and a budget of $T$ evolutionary iterations, discover an agent program $a^* \in \mathcal{A}_T$ maximizing held-out performance.

### Pseudocode
```text
Input: Seed archive A_0, validation set D_val, meta-agent M, iterations T, max_debug D
For t = 1 to T:
    1. prompt <- FormatArchive(A_{t-1})  # includes code, rationale, scores
    2. candidate <- M.propose(prompt)     # hypothesis + Python forward()
    3. candidate <- M.reflect_novelty(candidate, A_{t-1})
    4. For d = 1 to D:
         ok, err <- SandboxSmokeTest(candidate.code)
         If ok: break
         candidate <- M.debug(candidate, err)
    5. If not ok: continue
    6. score <- EvaluateInSandbox(candidate.code, D_val)
    7. A_t <- UpdateArchive(A_{t-1}, candidate, score)  # full or MAP-Elites cell
Return argmax_{a in A_T} score(a)
```

### Complexity
- **Meta-agent calls:** $O(T \cdot (2 + D))$ frontier LLM calls.
- **Validation evaluations:** $O(T \cdot |\mathcal{D}_{\text{val}}| \cdot \bar{c})$ base-model calls, where $\bar{c}$ is the mean LLM calls per task inside candidate programs.

### Edge Cases & Failure Modes
- **Infinite loops / runaway token bills:** A mutated program may write `while True:` with unbounded LLM calls. Always enforce hard per-task call caps and execution timeouts.
- **Benchmark leakage / hardcoding:** A Meta Agent might inspect validation input patterns and hardcode shortcuts. Enforce strict train/val/test splits and inspect winning code before deployment.
- **Archive bloat:** Passing 50 full programs exceeds context windows; use MAP-Elites or top-$K$ + random diverse sampling when formatting the archive prompt.
