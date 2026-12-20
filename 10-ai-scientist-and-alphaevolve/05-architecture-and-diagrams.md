# 05 — Architecture & Diagrams

## AlphaEvolve Asynchronous Discovery Loop

```mermaid
flowchart LR
    DB["Program Database<br/>(Island MAP-Elites)"] --> PS["Prompt Sampler<br/>(Parent + Top Inspirations)"]
    PS --> LLM["LLM Ensemble<br/>(Fast Exploration + Deep Reasoning)"]
    LLM --> DIFF["Apply SEARCH/REPLACE Diff"]
    DIFF --> E1{"Stage 1 Evaluator<br/>(Fast Correctness)"}
    E1 -- "Fail" --> X["Discard"]
    E1 -- "Pass" --> E2["Stage 2 Evaluator<br/>(Full Benchmark / Math Verifier)"]
    E2 --> DB
```

## The AI Scientist 4-Stage Research Loop

```mermaid
flowchart TD
    S1["1. Idea Generation<br/>+ Semantic Scholar Novelty Check"] --> S2["2. Iterative Experimentation<br/>(Code Edits, Runs, Plots)"]
    S2 --> S3["3. Automated Paper Write-up<br/>(LaTeX + Citations)"]
    S3 --> S4["4. Automated LLM Peer Review<br/>(ICLR Rubric Scoring)"]
    S4 -- "Archive High-Scoring Ideas" --> S1
```
