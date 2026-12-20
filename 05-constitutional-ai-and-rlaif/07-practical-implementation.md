# 07 — Practical Implementation Walkthrough

Run [`examples/cai_pipeline.py`](examples/cai_pipeline.py) and [`tests/test_cai_pipeline.py`](tests/test_cai_pipeline.py):

```bash
python3 05-constitutional-ai-and-rlaif/examples/cai_pipeline.py
python3 -m unittest discover -s 05-constitutional-ai-and-rlaif/tests -p "test_*.py" -v
```

Demonstrates: (1) multi-principle deterministic critique-and-revision, (2) position-debiased pairwise AI preference scoring (averaging `(A, B)` and `(B, A)`), and (3) exact soft Bradley-Terry cross-entropy loss + gradient step.
