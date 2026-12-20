# 03 — Coding & Debugging Interview Round

Practice implementing each of these 6 canonical functions from scratch in under 15 minutes without external libraries (reference solutions live in `implementations/` and module `examples/`):

1. **Unbiased `pass@k`** (`implementations/verifier-agent/verifier_agent.py`) — avoid floating-point overflow by using `math.comb` or log-space products.
2. **GRPO Group Advantage + DAPO Dynamic Filter** (`implementations/self-improving-agent/self_improver.py`) — handle zero-variance groups safely without `ZeroDivisionError`.
3. **RLEF Multi-Turn Loss Mask** (`04-tool-use-react-and-rlef/examples/react_rlef_lab.py`) — verify `1` for assistant tokens, `0` for environment tokens.
4. **UCT MCTS Node Selection & Backpropagation** (`06-multi-step-reasoning-and-planning/examples/planning_tree_lab.py`) — handle unvisited nodes ($N(s') = 0 \implies +\infty$).
5. **MemGPT FIFO Pressure Eviction** (`implementations/memory-agent/memory_agent.py`) — preserve chronological ordering into Recall Storage.
6. **Production Tool Guardrail & Budget Circuit Breaker** (`16-production-engineering-supplement/examples/production_guardrails_lab.py`) — enforce prompt-injection check, RBAC scope, USD ceiling, and HITL pause in exact precedence order.
