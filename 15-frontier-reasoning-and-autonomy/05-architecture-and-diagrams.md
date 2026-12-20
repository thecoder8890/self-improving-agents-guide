# 05 — Architecture & Diagrams

## Three Pillars of Frontier Autonomy

```mermaid
flowchart TD
    Core["Self-Improving Agent Core<br/>(Test-Time Search + RL + Memory)"] --> F1["Formal Neuro-Symbolic<br/>(Lean / Symbolic Verifier)"]
    Core --> F2["Autonomous Software / Digital<br/>(Repos, APIs, Multi-Agent Teams)"]
    Core --> F3["Embodied Robotics (VLA)<br/>(VLM Planner + Flow-Matching Control)"]
    F1 --> O["Open Frontiers:<br/>Continual Learning & Scalable Oversight"]
    F2 --> O
    F3 --> O
```
