# 04 — Algorithms

## Algorithm: Asynchronous Diff-Based Evolutionary Discovery (AlphaEvolve-Style)

### Pseudocode
```text
Input: Initial program P_0, evaluation cascade [E_1, ..., E_L], LLM ensemble {M_fast, M_pro}, budget B
Database DB <- InitializeIslands(P_0, E_1..E_L(P_0))
For step = 1 to B (asynchronously across workers):
    1. parent, inspirations <- DB.sample_parent_and_elites()
    2. prompt <- BuildDiffPrompt(parent, inspirations, metrics)
    3. M <- ChooseModel(p_pro)  # mostly fast model, periodically deep model
    4. diff <- M.generate_search_replace_diff(prompt)
    5. child <- ApplyDiff(parent, diff)
    6. scores <- RunEvaluationCascade(child, [E_1, ..., E_L])
    7. If scores.valid:
         DB.insert_map_elites(child, scores)
Return DB.global_best()
```

### Edge Cases & Failure Modes
- **Malformed diffs:** `SEARCH` block does not match parent verbatim $\to$ reject cleanly without crashing the worker loop.
- **Reward hacking the evaluator:** Evolved code may exploit floating-point tolerance, memoize test inputs, or read global state. Mitigate with randomized hidden test cases, strict process isolation, and analytical verification.
