# 05 — Architecture & Visual Explanations

## 1. CoT vs. Act-Only vs. ReAct [9]

```mermaid
flowchart TB
    subgraph CoT["CoT (Reason Only)"]
        C1["Thought 1"] --> C2["Thought 2 (Hallucination risk)"] --> C3["Answer"]
    end
    subgraph Act["Act Only"]
        A1["Action 1"] --> O1["Obs 1"] --> A2["Action 2 (No plan)"]
    end
    subgraph ReAct["ReAct (Reason + Act)"]
        R1["Thought 1"] --> R2["Action 1"] --> R3["Obs 1 (Grounded)"] --> R4["Thought 2 (Adapt)"] --> R5["Finish"]
    end
```

## 2. Multi-Turn RLEF Training Pipeline [10]

```mermaid
flowchart LR
    Prob["Coding Problem +<br/>Public Tests"] --> Pol["LLM Policy pi_theta"]
    Pol -->|"Code_t (mask=1)"| SB["Sandboxed Executor<br/>(Public Tests)"]
    SB -->|"Fail + Traceback (mask=0)"| Pol
    SB -->|"Pass / Max Turns"| Hid["Hidden Test Suite<br/>(Verifiable Reward R)"]
    Hid -->|"Reward + Masked LogProbs"| RL["PPO / GRPO<br/>Policy Update"]
    RL -->|"Updated Weights"| Pol
```
