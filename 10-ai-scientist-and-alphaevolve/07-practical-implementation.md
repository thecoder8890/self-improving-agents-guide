# 07 — Practical Implementation

See [`examples/alphaevolve_lab.py`](./examples/alphaevolve_lab.py) and [`tests/test_alphaevolve_lab.py`](./tests/test_alphaevolve_lab.py).

## What the Lab Implements
- **Diff Application Engine:** Parses and applies `SEARCH/REPLACE` code patches safely.
- **2-Stage Evaluation Cascade:** Stage 1 checks syntax & exact feasibility constraints on a bin-packing optimization problem; Stage 2 measures exact bin count across a benchmark suite.
- **Evolutionary Loop:** Evolves a naive First-Fit heuristic into First-Fit Decreasing (FFD) and Best-Fit Decreasing (BFD), proving monotonic improvement verified by deterministic evaluators.

```bash
python3 10-ai-scientist-and-alphaevolve/examples/alphaevolve_lab.py
python3 -m unittest discover -s 10-ai-scientist-and-alphaevolve/tests -v
```
