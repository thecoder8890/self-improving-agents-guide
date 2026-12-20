# 05 — Architecture & Visual Explanations

```mermaid
flowchart TB
    subgraph PPO["PPO (Actor + Critic)"]
        P1["Prompt q"] --> P2["1 Rollout o"]
        P2 --> P3["Critic Network V_psi<br/>(Extra 7B-70B Model)"]
        P3 --> P4["GAE Advantages -> Clip(1+-eps)"]
    end
    subgraph GRPO["GRPO (Critic-Free)"]
        G1["Prompt q"] --> G2["Group of G Rollouts"]
        G2 --> G3["Group Mean/Std Norm<br/>(No Critic!)"]
        G3 --> G4["Sample-Level Loss + KL"]
    end
    subgraph DAPO["DAPO (Long-CoT RL)"]
        D1["Prompt q"] --> D2["Dynamic Sampling<br/>(0 < correct < G)"]
        D2 --> D3["Clip-Higher (eps_low, eps_high)<br/>+ Token-Level Loss + Overlong Shaping"]
    end
```
