# 01 — Conceptual Foundations: Multi-Step Reasoning & Planning

## 1. Plain-Language Intuition

Linear ReAct is like walking through a maze without ever backtracking or drawing a map: if you make a wrong turn at Step 2, you stay trapped in that dead-end corridor until your budget runs out. Human engineers solve complex problems using three planning primitives:
1. **Backtracking & Tree Search (LATS [13], AB-MCTS [16]):** Explore multiple branches, evaluate partial progress, and backtrack when a branch hits a wall.
2. **Dynamic Decomposition (ADaPT [15]):** Attempt simple tasks directly; only break a subgoal into smaller steps when direct execution fails.
3. **Parallel Execution (SPRINT [14]):** Identify independent subgoals (e.g., querying three documents or running three checks) and execute them concurrently instead of serially.

Meanwhile, **SWiRL** [12] asks how to *train* the model itself to become a better multi-step planner and tool user via step-wise reinforcement learning over synthetic trajectories.
