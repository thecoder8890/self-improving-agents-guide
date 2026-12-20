# 05 — Architecture & Diagrams

## Modern Agent Evaluation Stack

```mermaid
flowchart TD
    B["Task Suites<br/>(METR Long-Horizon, GDPval, DeepScholar-Bench)"] --> H["Sandboxed Eval Harness<br/>(Deterministic Seeds + Cost/Latency Telemetry)"]
    H --> G1["Deterministic Verifiers<br/>(Unit Tests, Exact Checks)"]
    H --> G2["Live Citation / Faithfulness<br/>(DeepScholar-Bench)"]
    H --> G3["Expert Rubric / Pairwise Judge<br/>(GDPval)"]
    G1 --> M["Metrics Dashboard<br/>H_50, pass@k, pass^k, CPST, P95 Latency"]
    G2 --> M
    G3 --> M
```
