# 06 — Engineering Standards & Specifications Analysis

1. **Model Context Protocol (MCP) [S8]:** Standardizes how agent hosts discover and invoke external tools, resources, and prompts over JSON-RPC (stdio or Streamable HTTP)—eliminating $M \times N$ custom integration glue between $M$ models and $N$ enterprise tools.
2. **Stateful Durable Graphs (LangGraph / Temporal):** Modeling agent loops as explicit checkpointed state machines enables crash recovery, time-travel debugging, deterministic replay, and native pause/resume for Human-in-the-Loop approvals.
3. **OWASP Top 10 for LLM & Agentic Applications:** Highlights Prompt Injection, Excessive Agency, Sensitive Information Disclosure, and Unbounded Consumption as the primary production risk vectors.
