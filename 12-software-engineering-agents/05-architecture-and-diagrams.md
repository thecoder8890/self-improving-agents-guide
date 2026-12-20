# 05 — Architecture & Diagrams

## CodeMonkeys Parallel + Serial Compute Architecture

```mermaid
flowchart TD
    I["GitHub Issue + Repo"] --> C["Context Ranking<br/>(Select Relevant Files)"]
    C --> W1["Trajectory 1 (Serial Turns 1..T)<br/>-> Patch e_1 + Test t_1"]
    C --> W2["Trajectory 2 (Serial Turns 1..T)<br/>-> Patch e_2 + Test t_2"]
    C --> WK["Trajectory K (Serial Turns 1..T)<br/>-> Patch e_K + Test t_K"]
    W1 --> MAT["Cross-Evaluation Matrix M[i, j]<br/>(Every Patch x Every Valid Test)"]
    W2 --> MAT
    WK --> MAT
    MAT --> SEL["Majority / Consensus Patch Selection"]
```
