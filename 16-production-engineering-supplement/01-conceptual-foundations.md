# 01 — Conceptual Foundations: Production Agent Engineering

## Beginner-Friendly Introduction
A notebook demo agent only needs to work once on a clean prompt. A **production enterprise agent** (handling payments, KYC document reviews, cloud operations, or customer support) must operate reliably under hostile inputs, partial API outages, strict latency/cost budgets, and regulatory audit trails.

## Five Pillars of Production Agentic Systems
1. **Control-Plane / Data-Plane Separation:** Keep deterministic business state, authorization, and persistence in battle-tested backend services (Java Spring Boot, Go, or FastAPI + PostgreSQL/Redis); treat the LLM as an *untrusted reasoning engine* proposing structured intents.
2. **Standardized Tooling (MCP):** Use the **Model Context Protocol (MCP)** to expose typed, versioned, permission-scoped tools instead of ad-hoc brittle glue code.
3. **Asynchronous Event-Driven Orchestration:** Long-horizon agents run for seconds to hours; decouple request submission from execution via **Kafka** topics, durable state machines (LangGraph / Temporal), and idempotency keys.
4. **Defense-in-Depth Security & HITL:** Enforce prompt-injection scanners, RBAC/ABAC tool scopes, output schema validation, and mandatory human approval for high-impact write actions.
5. **Observability & FinOps:** Trace every LLM call, tool invocation, token count, latency span, and USD cost via **OpenTelemetry** with hard per-request and per-tenant circuit breakers.
