# 11 — Interview Questions

### Q1: Design a fault-tolerant, auditable AI agent platform inside a bank running Java Spring Boot and Kafka.
**Strong Answer:** Keep Spring Boot as the system-of-record and security perimeter (JWT/OAuth, rate limits, idempotency). Offload multi-step agent orchestration to stateless Python workers (LangGraph/FastAPI) communicating via Kafka topics with durable PostgreSQL checkpoints. Expose internal banking APIs via scoped MCP servers with read-only defaults, enforce strict token/USD budgets and circuit breakers, route any monetary or state-mutating action to an asynchronous HITL approval queue, and emit immutable OpenTelemetry audit logs for compliance.

### Q2: How do you defend against indirect prompt injection when an agent browses external websites or reads customer PDFs?
**Strong Answer:** Assume prompt injection *will* bypass text filters, so enforce **structural least privilege**: (1) isolate untrusted data in clearly delimited data blocks, (2) never give a data-reading agent unrestricted write/exfiltration tools (e.g., arbitrary HTTP POST or email send), (3) validate all tool arguments against strict schemas and allowlists, and (4) require out-of-band human confirmation for any state-changing action.
