# 05 — Architecture & Visual Explanations

```mermaid
flowchart LR
    Sel["1. Select (UCT / Thompson)"] --> Exp["2. Expand (LLM + Env Obs)"]
    Exp --> Eval["3. Evaluate (LM + Consistency)"]
    Eval --> Sim["4. Simulate / Terminal Check"]
    Sim --> BP["5. Backpropagate Values"]
    BP -->|"On Failure"| Ref["6. Verbal Reflection Memory"]
    Ref --> Sel
```

```mermaid
flowchart TB
    T["Task (depth d)"] --> Exec["Flat Executor"]
    Exec -->|"Success"| Done["Return Success"]
    Exec -->|"Fail & d < d_max"| Plan["LLM Planner Decompose"]
    Plan --> Sub1["Subtask 1 -> ADaPT(d+1)"]
    Plan --> Sub2["Subtask 2 -> ADaPT(d+1)"]
```
