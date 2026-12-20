# 04 — Algorithms

## Algorithm: Guarded Production Agent Execution Loop
```text
Input: Task req, CallerContext auth, Budget(max_steps, max_usd), ToolRegistry(MCP)
1. Validate auth & check IdempotencyStore(req.idempotency_key) -> return cached if already completed
2. For step = 1 to max_steps:
     If spent_usd >= max_usd: return Abort("BUDGET_EXCEEDED")
     proposal <- LLM.step(state)
     spent_usd += proposal.cost_usd
     If proposal.is_tool_call:
         tool <- ToolRegistry.get(proposal.tool_name)
         If not auth.has_scope(tool.required_scope):
             state.append(Error("UNAUTHORIZED_TOOL"))
             continue
         If tool.risk_level == "HIGH":
             return PauseForHITLApproval(req.id, proposal)
         obs <- CircuitBreaker.call(tool, proposal.args, timeout=tool.timeout_s)
         state.append(SanitizeUntrustedOutput(obs))
     Else:
         PersistResult(req.idempotency_key, proposal.final_answer)
         return Success(proposal.final_answer)
return Abort("MAX_STEPS_EXCEEDED")
```
