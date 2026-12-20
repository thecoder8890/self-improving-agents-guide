# 07 — Practical Implementation

See the complete offline-runnable lab in [`examples/adas_evolution_lab.py`](./examples/adas_evolution_lab.py) and its unit tests in [`tests/test_adas_evolution_lab.py`](./tests/test_adas_evolution_lab.py).

## What the Lab Implements
1. **Deterministic Mock Base Model:** Simulates an LLM whose single-call accuracy is 55%, while verification/critique and multi-sample voting boost accuracy realistically.
2. **MAP-Elites Archive:** Stores agent workflows indexed by behavioral niche `(call_budget_bin, uses_verifier)` and tracks the overall QD-Score across generations.
3. **Mock Meta Agent:** Conditioned on the current archive, proposes mutated workflows (e.g., adding self-consistency voting, critique-and-revise loops, or specialist routing) with hard call-budget enforcement.
4. **Evaluation Harness:** Scores each candidate on a deterministic validation benchmark and asserts monotonic QD-Score improvement and held-out transfer.

## Running the Lab
```bash
python3 09-open-ended-evolution-and-adas/examples/adas_evolution_lab.py
python3 -m unittest discover -s 09-open-ended-evolution-and-adas/tests -v
```
