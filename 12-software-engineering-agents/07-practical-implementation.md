# 07 — Practical Implementation

See [`examples/swe_agent_lab.py`](./examples/swe_agent_lab.py) and [`tests/test_swe_agent_lab.py`](./tests/test_swe_agent_lab.py).

## What the Lab Implements
1. **CodeMonkeys Cross-Testing Selector:** Filters out weak tests that pass on the buggy base code, builds the patch-vs-test pass matrix, and selects the consensus winning patch.
2. **KernelBench `fast_p` Evaluator:** Computes `fast_0`, `fast_1`, and `fast_2` from correctness flags and latency ratios.

```bash
python3 12-software-engineering-agents/examples/swe_agent_lab.py
python3 -m unittest discover -s 12-software-engineering-agents/tests -v
```
