# Module 06 — Multi-Step Reasoning & Planning

**Official CS329A Alignment:** Lecture 5 — *Multi-step Reasoning/Planning* (Mon Oct 6, 2025; YouTube Part 5, 1:14:56)  
**Prerequisites:** [Module 04: Tool Use, ReAct & RLEF](../04-tool-use-react-and-rlef/README.md)

## Learning Objectives

After completing this module, you will be able to:
1. Explain why flat linear ReAct trajectories fail on long-horizon, branching, or parallelizable tasks.
2. Analyze **SWiRL** [12]: synthetic multi-step trajectory decomposition and why **process-filtered** step-wise RL generalizes across tasks (HotPotQA $\leftrightarrow$ GSM8K).
3. Derive **LATS (Language Agent Tree Search)** [13]: unifying MCTS, UCT selection, LLM value scoring, environment feedback, and verbal reflection.
4. Contrast **SPRINT** [14] (interleaved planning + parallelized execution), **ADaPT** [15] (recursive as-needed decomposition), and **AB-MCTS** (*Wider or Deeper?*, [16]) (Bayesian adaptive width-vs-depth tree search).
5. Implement and unit-test a UCT tree-search planner (LATS-style) and recursive ADaPT controller offline.

## Module Contents

| File | Topic |
|---|---|
| [01-conceptual-foundations.md](01-conceptual-foundations.md) | Why linear reasoning breaks on long horizons; tree search, decomposition & parallelism |
| [02-detailed-explanation.md](02-detailed-explanation.md) | SWiRL, LATS, SPRINT, ADaPT, and AB-MCTS in depth |
| [03-mathematical-foundations.md](03-mathematical-foundations.md) | UCT / UCB1, LATS composite value function, AB-MCTS Bayesian widening vs. deepening |
| [04-algorithms.md](04-algorithms.md) | LATS 6-phase MCTS loop, ADaPT recursive controller, and AB-MCTS `GEN`-node selection |
| [05-architecture-and-diagrams.md](05-architecture-and-diagrams.md) | Mermaid diagrams for LATS MCTS cycle, ADaPT recursion, and SPRINT parallel execution |
| [06-research-paper-analysis.md](06-research-paper-analysis.md) | Structured analysis of all 5 Lecture 5 assigned papers ([12]–[16]) |
| [07-practical-implementation.md](07-practical-implementation.md) | Walkthrough of `examples/planning_tree_lab.py` and unit tests |
| [08-real-world-applications.md](08-real-world-applications.md) | Multi-file software architecture, web navigation, and parallel research workflows |
| [09-limitations-and-challenges.md](09-limitations-and-challenges.md) | Irreversible world actions, tree-search cost, context contamination, and decomposition errors |
| [10-practice-questions.md](10-practice-questions.md) | 10 MCQs, 5 short-answer, 3 math problems, 2 coding exercises, 1 research discussion |
| [11-interview-questions.md](11-interview-questions.md) | 5 interview questions on MCTS, ADaPT, SWiRL, and width vs. depth |
| [12-summary-and-cheatsheet.md](12-summary-and-cheatsheet.md) | Quick reference equations and planning strategy matrix |
| [references.md](references.md) | Verified Lecture 5 references |
