# 07 — Practical Implementation

See [`examples/frontier_autonomy_lab.py`](./examples/frontier_autonomy_lab.py) and [`tests/test_frontier_autonomy_lab.py`](./tests/test_frontier_autonomy_lab.py).

## What the Lab Implements
- **Neuro-Symbolic Formal Proof Search:** A deterministic symbolic algebra verifier paired with a neural-style tactic proposer that proves algebraic identities via best-first search—rejecting invalid tactics deterministically.
- **Multi-Agent Planner-Verifier-Executor Coordination:** Demonstrates role-separated handoff with formal contract checking.

```bash
python3 15-frontier-reasoning-and-autonomy/examples/frontier_autonomy_lab.py
python3 -m unittest discover -s 15-frontier-reasoning-and-autonomy/tests -v
```
