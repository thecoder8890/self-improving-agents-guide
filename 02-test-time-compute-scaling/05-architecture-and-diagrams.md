# 05 — Architecture & Visual Explanations

## 1. Parallel Sampling vs. PRM Beam Search vs. Sequential Revision

```mermaid
flowchart TB
    subgraph Parallel["Parallel Best-of-N"]
        P0["Prompt x"] --> P1["Sample 1"]
        P0 --> P2["Sample 2"]
        P0 --> P3["Sample N"]
        P1 & P2 & P3 --> PV["Verifier / Vote"]
    end
    subgraph Beam["PRM Beam Search"]
        B0["Prompt x"] --> B1["Step 1 Expansions"]
        B1 -->|"PRM Prune Top-B"| B2["Step 2 Expansions"]
        B2 -->|"PRM Prune Top-B"| B3["Final Answer"]
    end
    subgraph Seq["Sequential Revision"]
        S0["Prompt x"] --> S1["Draft 1"]
        S1 -->|"Critique / Feedback"| S2["Revision 2"]
        S2 -->|"Critique / Feedback"| S3["Final Answer"]
    end
```

## 2. Archon Layered Inference-Time Architecture [2]

```mermaid
flowchart LR
    In["Instruction Prompt"] --> G["Layer 1: Generator(s)<br/>(1 or more LLMs)"]
    G --> C["Layer 2: Critic<br/>(Strengths & Weaknesses)"]
    C --> R["Layer 3: Ranker / Verifier<br/>(Filter Top-K)"]
    R --> F["Layer 4: Fuser<br/>(Synthesize Best Candidate)"]
    F --> Out["Final Response"]
```
