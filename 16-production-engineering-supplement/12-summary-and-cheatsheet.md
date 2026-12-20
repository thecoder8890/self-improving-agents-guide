# 12 — Summary & Cheatsheet

- **Architecture:** Spring Boot (auth/ledger) $\leftrightarrow$ Kafka $\leftrightarrow$ Python Agent Worker (checkpointed state machine) $\leftrightarrow$ Scoped MCP Tools.
- **Cost Law:** Multi-turn uncached prompts scale $O(T^2)$; enforce KV prefix caching + `max_steps` + `max_usd` circuit breakers.
- **Security Rule:** Treat LLM outputs as untrusted; enforce RBAC scope checks, schema validation, and HITL gates for high-risk mutations.
- **Observability:** OpenTelemetry traces per turn (tokens, latency, tool status, USD cost, correlation ID).
