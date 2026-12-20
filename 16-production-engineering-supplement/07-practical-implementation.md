# 07 — Practical Implementation

See [`examples/production_guardrails_lab.py`](./examples/production_guardrails_lab.py) and [`tests/test_production_guardrails_lab.py`](./tests/test_production_guardrails_lab.py).

## What the Lab Implements
- **RBAC Scope Enforcer & HITL Gate:** Blocks unauthorized tool calls and pauses high-risk write tools (`wire_transfer`) for human approval.
- **Prompt Injection Sanitizer:** Flags untrusted tool outputs attempting instruction overrides.
- **Budget & Circuit Breaker Guard:** Enforces hard USD cost ceilings and trips on repeated downstream tool failures.

```bash
python3 16-production-engineering-supplement/examples/production_guardrails_lab.py
python3 -m unittest discover -s 16-production-engineering-supplement/tests -v
```
