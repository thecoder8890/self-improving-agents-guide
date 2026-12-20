# 07 — Practical Implementation Walkthrough

Run [`examples/star_bootstrap_lab.py`](examples/star_bootstrap_lab.py) and [`tests/test_star_bootstrap_lab.py`](tests/test_star_bootstrap_lab.py):

```bash
python3 07-self-training-and-star/examples/star_bootstrap_lab.py
python3 -m unittest discover -s 07-self-training-and-star/tests -p "test_*.py" -v
```

Simulates multi-iteration STaR vs. rejection-sampling-only (no rationalization) and verifies that rationalization accelerates coverage and accuracy across iterations.
