# 05 — Architecture & Diagrams

## Enterprise Hybrid Spring Boot + Python LangGraph + Kafka + MCP Architecture

```mermaid
flowchart LR
    Client["Web / Mobile Client"] --> SB["Java Spring Boot Gateway<br/>(Auth, RBAC, Idempotency)"]
    SB --> K1["Kafka: agent.tasks.requested"]
    K1 --> PY["Python Agent Worker<br/>(FastAPI + LangGraph + Budget Guard)"]
    PY <--> R["Redis / Postgres<br/>(Checkpoints + Semantic Cache)"]
    PY <--> MCP["MCP Tool Servers<br/>(Scoped Least-Privilege APIs)"]
    PY -- "High-Risk Action" --> HITL["HITL Approval Queue"]
    PY --> K2["Kafka: agent.tasks.completed"]
    PY -.-> OTEL["OpenTelemetry / Grafana<br/>(Traces, Cost, Latency, Errors)"]
```
