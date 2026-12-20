# 07 — Practical Implementation Walkthrough

Run the offline simulation in [`examples/test_time_scaling.py`](examples/test_time_scaling.py) and its unit tests in [`tests/test_test_time_scaling.py`](tests/test_test_time_scaling.py):

```bash
python3 02-test-time-compute-scaling/examples/test_time_scaling.py
pytest 02-test-time-compute-scaling/tests/test_test_time_scaling.py -v
```

## What the Implementation Demonstrates
1. **`unbiased_pass_at_k(n, c, k)`:** Numerically stable product implementation of $1 - \binom{n-c}{k}/\binom{n}{k}$.
2. **`majority_vote` vs. `weighted_best_of_n`:** Compares unweighted Self-Consistency against PRM/verifier-weighted Best-of-N on a synthetic benchmark of easy, medium, and hard problems.
3. **`DifficultyAwareAllocator`:** Routes easy problems to small sample budgets ($N=2$) and hard problems to wide budgets ($N=16$), demonstrating higher accuracy at lower total sample cost than uniform allocation.
