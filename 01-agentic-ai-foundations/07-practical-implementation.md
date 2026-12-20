# 07 — Practical Implementation Walkthrough

This module includes a complete, offline-runnable minimal closed-loop agent in [`examples/minimal_agent.py`](examples/minimal_agent.py) with unit tests in [`tests/test_minimal_agent.py`](tests/test_minimal_agent.py).

## 1. Design Highlights

- **Model Abstraction (`LLMProvider`):** Decouples agent logic from any vendor SDK. The included `ScriptedMockLLM` lets you deterministically test multi-step tool use, verifier rejection, and recovery offline.
- **Sandboxed Tool Registry:** Exposes an explicit allow-listed `calculator` tool using Python's `ast` parser (never raw `eval()`), demonstrating safe tool execution from Day 1.
- **Explicit Verifier Hook:** Validates the candidate answer before accepting termination; if verification fails, diagnostic feedback is fed back into the agent's context for self-correction.
- **Circuit Breakers & Telemetry:** Enforces `max_steps` and tracks step count, tool calls, and verifier rejections.

## 2. Running the Example & Tests

```bash
python3 01-agentic-ai-foundations/examples/minimal_agent.py
pytest 01-agentic-ai-foundations/tests/test_minimal_agent.py -v
```

## 3. Code Walkthrough

1. `AgentConfig` defines `max_steps` and `retry_on_verify_fail`.
2. `safe_eval_arithmetic(expr)` parses an AST allowing only numeric literals and `+`, `-`, `*`, `/`, `**` operators—preventing code injection.
3. `MinimalAgent.run(task, verifier)` executes Algorithm 1 from `04-algorithms.md`:
   - Parses `ACTION: tool(arg)` or `FINAL: answer`.
   - Detects repeated identical tool calls to prevent infinite loops.
   - Invokes `verifier(answer)` on `FINAL:` and injects feedback on failure.
4. `AgentResult` returns `status`, `answer`, `steps`, `tool_calls`, and the full `trace` for post-hoc evaluation.
