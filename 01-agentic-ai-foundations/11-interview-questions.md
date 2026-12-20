# 11 — Conceptual & Architectural Interview Questions (Module 01)

## Q1. When should you build a deterministic workflow instead of an autonomous agent?
**Strong Answer:** Use a deterministic workflow whenever the control-flow graph, tool sequence, and edge cases are known in advance (e.g., standard ETL, fixed invoice extraction, templated customer-support routing). Workflows offer predictable latency, lower cost, and deterministic compliance audits. Choose an autonomous agent only when the solution path cannot be hardcoded—such as multi-file bug fixing, open-ended research, or adaptive troubleshooting—where dynamic tool selection and iterative error recovery justify higher latency and verification overhead.

## Q2. How do you prevent an autonomous agent from entering an infinite loop or blowing up API costs in production?
**Strong Answer:** Enforce four orthogonal guardrails outside the LLM: (1) hard `max_steps` and `token_budget` circuit breakers; (2) a `(tool_name, normalized_args)` cycle detector that intercepts duplicate failing calls and injects a reflection prompt or aborts; (3) per-tool execution timeouts and rate limits; and (4) cost-per-solved-task telemetry alerts with automatic fallback to a simpler policy or human escalation.

## Q3. Explain the three axes of self-improvement in CS329A and when each is appropriate.
**Strong Answer:**
- *Within-task (Test-Time Compute):* Best when weights are frozen (API models) and tasks have verifiable outputs—spend extra inference budget via Best-of-N, PRMs, or tree search.
- *Across-task (Memory):* Best when personalization, long-running projects, or recurring domain heuristics matter without retraining weights.
- *Across-generation (Train-Time RL / Evolution):* Best when serving high query volumes where amortizing upfront RL (GRPO/DAPO/RLEF) or evolutionary code search (AlphaEvolve) lowers per-query inference cost while raising capability ceilings.

## Q4. Why does adding a verifier with 90% error-detection recall yield a disproportionate gain on long-horizon tasks?
**Strong Answer:** Because open-loop reliability decays exponentially ($p^H$). Catching and retrying failed steps locally transforms per-step reliability from $p$ to $p(1 + d(1-p))$. Raising $p$ from $0.85$ to $0.965$ over $H=10$ steps lifts end-to-end reliability from $19.7\%$ to $69.9\%$. However, this gain depends on **low false-positive rates** (precision): if the verifier falsely accepts broken steps, errors still propagate downstream.

## Q5. How would you design a safe tool-execution boundary for a coding or enterprise agent?
**Strong Answer:** Treat all LLM outputs and external observations as untrusted input. Enforce JSON schema validation, explicit allow-listed tools, least-privilege IAM scopes, ephemeral container/sandbox isolation (no host filesystem or unrestricted egress), read-vs-write separation, and policy-gated human approval before irreversible external mutations.
