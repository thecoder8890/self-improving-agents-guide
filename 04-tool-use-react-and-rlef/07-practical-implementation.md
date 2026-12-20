# 07 — Practical Implementation Walkthrough

Run [`examples/react_rlef_lab.py`](examples/react_rlef_lab.py) and [`tests/test_react_rlef_lab.py`](tests/test_react_rlef_lab.py):

```bash
python3 04-tool-use-react-and-rlef/examples/react_rlef_lab.py
python3 -m unittest discover -s 04-tool-use-react-and-rlef/tests -p "test_*.py" -v
```

## Components Implemented
1. **`SandboxedPythonRunner`:** Executes candidate Python functions in an isolated subprocess with a strict wall-clock timeout and returns structured `(passed, stdout, stderr)` feedback.
2. **`ReActCodeAgent`:** Runs a multi-turn Thought $\to$ Code $\to$ Public-Test-Feedback $\to$ Repair loop and then evaluates the final patch against **hidden** tests (demonstrating RLEF's public-vs-hidden separation).
3. **`build_rlef_loss_mask`:** Constructs the exact token-level action mask (`1` for model tokens, `0` for environment feedback tokens) required for multi-turn RL training.
