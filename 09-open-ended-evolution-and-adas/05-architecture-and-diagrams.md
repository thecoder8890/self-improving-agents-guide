# 05 — Architecture & Diagrams

## Meta Agent Search Loop (ADAS)

```mermaid
flowchart TD
    A["Seed Archive A_0<br/>(CoT, Self-Consistency, Debate, Reflexion)"] --> B["Meta Agent LLM<br/>(Propose Novel Python forward())"]
    B --> C["Self-Reflection<br/>(Novelty & Code Quality Check)"]
    C --> D{"Sandbox Smoke Test<br/>Pass?"}
    D -- "No (<= D retries)" --> E["Meta Agent Debug<br/>(Fix Traceback)"]
    E --> D
    D -- "Yes" --> F["Evaluate on D_val<br/>(Frozen Base Model + Hard Call Cap)"]
    F --> G["Archive / MAP-Elites Grid<br/>Update (Code + Fitness + Behavior)"]
    G --> B
```

## Prompt Optimization vs. ADAS Program Search

```mermaid
flowchart LR
    subgraph PO["Prompt / Hyperparameter Optimization"]
        P1["Fixed Workflow Graph"] --> P2["Tune System Prompt Strings"]
        P2 --> P3["Bounded Expressivity"]
    end
    subgraph ADAS["ADAS (Code-Space Search)"]
        A1["Turing-Complete Python Space"] --> A2["Invent Control Flow, Verification, Ensembles"]
        A2 --> A3["Open-Ended Architectural Discovery"]
    end
```
