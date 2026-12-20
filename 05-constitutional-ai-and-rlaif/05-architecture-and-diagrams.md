# 05 — Architecture & Visual Explanations

## Two-Stage Constitutional AI Pipeline [11]

```mermaid
flowchart TB
    subgraph S1["Stage 1: Supervised Learning (SL-CAI)"]
        P1["Red-Team Prompt x"] --> G0["Helpful Model y_0"]
        G0 --> CR["Critique against Principle c_k"]
        CR --> RV["Revise -> y_1..y_R"]
        RV --> SFT["Fine-Tune SL-CAI Model"]
    end
    subgraph S2["Stage 2: RL from AI Feedback (RL-CAI)"]
        SFT --> Pair["Sample Pair (y_A, y_B)"]
        Pair --> FB["AI Feedback Model + CoT<br/>+ Sampled Principle"]
        FB --> PM["Train Preference Model r_phi"]
        PM --> PPO["RL Optimization (PPO + KL)"]
        PPO --> Final["Aligned Helpful & Harmless Agent"]
    end
```
