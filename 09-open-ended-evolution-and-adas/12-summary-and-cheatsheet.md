# 12 — Summary & Cheatsheet

- **Core Paradigm [20]:** Search over Turing-complete Python agent programs (`forward()`) rather than hand-designing scaffolds.
- **Meta Agent Search Loop:** Seed Archive $\to$ Propose Novel Agent $\to$ Reflect & Debug $\to$ Sandbox Evaluate $\to$ Update Archive.
- **MAP-Elites QD-Score:** $\text{QD}(\mathcal{A}) = \sum_{k=1}^K \max_{a \in \mathcal{A}: b(a)=k} F(a)$ preserves behavioral diversity and stepping stones.
- **Key Risk:** Validation overfitting, runaway call budgets, and unsafe code execution—mitigate with 3-way splits, cost penalties, and air-gapped sandboxes.
