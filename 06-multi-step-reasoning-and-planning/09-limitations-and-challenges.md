# 09 — Limitations & Open Challenges

1. **Irreversible Real-World Actions:** MCTS backtracking requires checkpointing/resetting state—easy in code sandboxes, impossible after sending an email or charging a credit card.
2. **Token & Latency Cost:** Expanding $n$ branches per node across depth $d$ multiplies API calls rapidly unless guided by strong value functions or adaptive branching (AB-MCTS).
3. **Decomposition Granularity:** Over-decomposing tasks introduces coordination errors; under-decomposing leaves subtasks too hard for the executor [15].
