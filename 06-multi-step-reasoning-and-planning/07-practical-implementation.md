# 07 — Practical Implementation Walkthrough

Run [`examples/planning_tree_lab.py`](examples/planning_tree_lab.py) and [`tests/test_planning_tree_lab.py`](tests/test_planning_tree_lab.py):

```bash
python3 06-multi-step-reasoning-and-planning/examples/planning_tree_lab.py
python3 -m unittest discover -s 06-multi-step-reasoning-and-planning/tests -p "test_*.py" -v
```

Implements: (1) UCT selection and backpropagation on a LATS-style search tree, and (2) the recursive ADaPT `AND`/`OR` controller with depth caps.
