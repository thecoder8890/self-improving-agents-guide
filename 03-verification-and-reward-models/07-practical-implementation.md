# 07 — Practical Implementation Walkthrough

Run [`examples/verifier_lab.py`](examples/verifier_lab.py) and [`tests/test_verifier_lab.py`](tests/test_verifier_lab.py):

```bash
python3 03-verification-and-reward-models/examples/verifier_lab.py
python3 -m unittest discover -s 03-verification-and-reward-models/tests -p "test_*.py" -v
```

## Components Implemented
1. **`prm_score_product` & `prm_score_min`:** Step-level aggregation showing how PRMs reject trajectories with a single flawed intermediate step.
2. **`math_shepherd_estimate`:** Implements both Hard Estimation (HE) and Soft Estimation (SE) from Monte Carlo rollout outcomes.
3. **`WeakVerifierEnsemble`:** Implements Bayes log-odds aggregation over multiple noisy binary verifiers and verifies that the ensemble outperforms every individual weak verifier on synthetic candidate pools.
