# Module 16: Production Agentic AI Engineering *(Independent Supplement)*

> **Transparency Note:** This module is an **independently developed engineering supplement** and is **not** part of the official Stanford CS329A Autumn 2025 syllabus. It bridges CS329A's research algorithms into enterprise production architectures (FastAPI, Java Spring Boot, Kafka, MCP, Redis, LangGraph, OpenTelemetry, security, and FinOps).

**Prerequisites:** [Module 12](../12-software-engineering-agents/README.md), [Module 13](../13-agent-memory-and-context/README.md), [Module 14](../14-agent-evaluation-and-long-horizon/README.md)

## Learning Objectives
1. Design event-driven, fault-tolerant agent architectures integrating **Python (FastAPI / LangGraph)** and **Java (Spring Boot)** microservices over **Apache Kafka** and **Redis**.
2. Apply the **Model Context Protocol (MCP)** to standardize tool discovery, typed schemas, and least-privilege authorization.
3. Implement defense-in-depth security against **prompt injection**, **SSRF**, **data exfiltration**, and unauthorized tool execution, plus **Human-in-the-Loop (HITL)** approval gates.
4. Enforce production SLAs: **token/cost budgets**, **circuit breakers**, **idempotency keys**, and **OpenTelemetry** distributed trace observability.
5. Run an offline production guardrails, budget-enforcement, and circuit-breaker lab (`examples/production_guardrails_lab.py`).

## Module Map
- [01-conceptual-foundations.md](./01-conceptual-foundations.md)
- [02-detailed-explanation.md](./02-detailed-explanation.md)
- [03-mathematical-foundations.md](./03-mathematical-foundations.md)
- [04-algorithms.md](./04-algorithms.md)
- [05-architecture-and-diagrams.md](./05-architecture-and-diagrams.md)
- [06-research-paper-analysis.md](./06-research-paper-analysis.md)
- [07-practical-implementation.md](./07-practical-implementation.md)
- [08-real-world-applications.md](./08-real-world-applications.md)
- [09-limitations-and-challenges.md](./09-limitations-and-challenges.md)
- [10-practice-questions.md](./10-practice-questions.md)
- [11-interview-questions.md](./11-interview-questions.md)
- [12-summary-and-cheatsheet.md](./12-summary-and-cheatsheet.md)
- [references.md](./references.md)
