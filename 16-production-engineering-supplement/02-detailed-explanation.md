# 02 — Detailed Theoretical & Architectural Explanation

## Hybrid Java Spring Boot + Python AI Orchestrator Architecture
In enterprise FinTech and large-scale SaaS, core transactional systems (ledger, KYC, fraud rules, IAM) live in **Java Spring Boot** microservices, while ML/agent orchestration lives in **Python (FastAPI + LangGraph)**. The cleanest production pattern is **event-driven decoupling**:
- Spring Boot API validates user auth/RBAC, assigns a correlation/idempotency ID, and publishes a command event to Kafka (`agent.tasks.requested`).
- Python Agent Worker consumes the event, checkpoints state after every graph node in PostgreSQL/Redis, calls MCP tool servers (which wrap Spring Boot internal APIs with scoped service tokens), and emits structured results to `agent.tasks.completed` or `agent.approvals.required`.

## Security Threat Model for Agents
1. **Indirect Prompt Injection:** Malicious text hidden inside a retrieved web page, PDF, or email instructing the agent to exfiltrate secrets or transfer funds.
2. **Confused Deputy / Over-Privileged Tools:** An agent holding admin credentials executes a destructive action on behalf of a low-privilege user. **Fix:** Propagate the caller's exact OAuth/JWT scopes down to every MCP tool call and require out-of-band HITL confirmation for mutations.
3. **Denial-of-Wallet (Infinite Loops):** A buggy or adversarially prompted agent loops tool calls until it burns thousands of dollars. **Fix:** Hard caps on `max_steps`, `max_tokens`, `max_usd_cost`, and wall-clock timeout.
