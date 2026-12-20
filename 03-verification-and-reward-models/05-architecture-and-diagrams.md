# 05 — Architecture & Visual Explanations

## 1. ORM vs. PRM Scoring Architecture

```mermaid
flowchart TB
    P["Problem p + Steps s_1 -> s_2 -> s_3 -> Answer a"]
    P --> ORM["Outcome Reward Model (ORM)<br/>Single scalar score r(p, s) at EOS"]
    P --> PRM1["PRM(p, s_1) = 0.95"]
    P --> PRM2["PRM(p, s_1..2) = 0.15 (Error!)"]
    P --> PRM3["PRM(p, s_1..3) = 0.90"]
    PRM1 & PRM2 & PRM3 --> AGG["Product / Min Aggregator<br/>Score = 0.13 (Rejected)"]
```

## 2. Weaver Weak-Verifier Ensembling & Distillation [5]

```mermaid
flowchart LR
    Cand["Candidate Solutions<br/>(x, y_1..y_N)"] --> V1["Weak Verifier 1<br/>(Small RM)"]
    Cand --> V2["Weak Verifier 2<br/>(LLM Judge A)"]
    Cand --> V3["Weak Verifier 3<br/>(Rule / Format Check)"]
    V1 & V2 & V3 --> WS["Weak-Supervision<br/>Aggregator (Weaver)"]
    WS -->|"Combined Pseudo-Labels"| Distill["Distilled 400M<br/>Cross-Encoder Verifier"]
    Distill --> Serve["Fast Best-of-N Serving"]
```
