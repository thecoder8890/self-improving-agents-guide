# 07 — Practical Implementation

See [`examples/agent_eval_lab.py`](./examples/agent_eval_lab.py) and [`tests/test_agent_eval_lab.py`](./tests/test_agent_eval_lab.py).

## What the Lab Implements
- Computes `pass@1`, `pass^k`, **Cost Per Solved Task (CPST)**, and compounding horizon survival $(1 - \varepsilon)^T$.
- Estimates **METR $H_{50}$ and $H_{80}$** from logistic parameters $(\beta_0, \beta_1)$ and compares two agent profiles on cost-reliability trade-offs.

```bash
python3 14-agent-evaluation-and-long-horizon/examples/agent_eval_lab.py
python3 -m unittest discover -s 14-agent-evaluation-and-long-horizon/tests -v
```
