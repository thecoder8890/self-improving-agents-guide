# 07 — Practical Implementation Walkthrough

Run [`examples/grpo_dapo_lab.py`](examples/grpo_dapo_lab.py) and [`tests/test_grpo_dapo_lab.py`](tests/test_grpo_dapo_lab.py):

```bash
python3 08-train-time-rl-scaling-grpo-dapo/examples/grpo_dapo_lab.py
python3 -m unittest discover -s 08-train-time-rl-scaling-grpo-dapo/tests -p "test_*.py" -v
```

Implements exact GRPO group-relative advantages, Schulman unbiased KL estimator, DAPO Dynamic Sampling filter, Clip-Higher surrogate loss, and compares sample-level (GRPO) vs. token-level (DAPO) loss normalization.
