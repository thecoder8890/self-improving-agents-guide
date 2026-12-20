# Module 01 — Agentic AI Foundations

**Official CS329A Alignment:** Lecture 1 — *Course Overview* (Mon Sep 22, 2025; YouTube Part 1, 1:09:42)  
**Prerequisites:** [Module 00: Prerequisites](../00-prerequisites/README.md)

## Learning Objectives

After completing this module, you will be able to:
1. Distinguish a **chatbot**, a **deterministic workflow**, and an **autonomous self-improving AI agent**.
2. Formalize the core **Reason → Act → Observe → Improve** agent execution lifecycle.
3. Explain the **three temporal axes of agent self-improvement**: test-time compute (within a single task), episodic/procedural memory (across tasks), and train-time RL/evolution (across model/code generations).
4. Compare single-agent versus multi-agent topologies and identify when human-in-the-loop (HITL) gates are mandatory.
5. Implement and unit-test a minimal, deterministic, logged agent loop in Python without paid API dependencies.

## Module Contents

| File | Topic |
|---|---|
| [01-conceptual-foundations.md](01-conceptual-foundations.md) | Beginner-friendly mental models: chatbot vs. workflow vs. agent |
| [02-detailed-explanation.md](02-detailed-explanation.md) | Deep dive into autonomy, feedback loops, and CS329A's self-improvement taxonomy |
| [03-mathematical-foundations.md](03-mathematical-foundations.md) | POMDP/MDP formulation, trajectory probability, and expected utility with worked example |
| [04-algorithms.md](04-algorithms.md) | Core agent execution loop algorithm, complexity, edge cases, and failure modes |
| [05-architecture-and-diagrams.md](05-architecture-and-diagrams.md) | Original Mermaid architecture, sequence, and single- vs. multi-agent comparison diagrams |
| [06-research-paper-analysis.md](06-research-paper-analysis.md) | Course framing synthesis linking Lecture 1 to the 34-paper CS329A curriculum |
| [07-practical-implementation.md](07-practical-implementation.md) | Complete walkthrough of `examples/minimal_agent.py` and `tests/test_minimal_agent.py` |
| [08-real-world-applications.md](08-real-world-applications.md) | Coding agents, STEM research assistants, FinTech/KYC automation, and robotics |
| [09-limitations-and-challenges.md](09-limitations-and-challenges.md) | Compounding horizon errors, reward hacking, non-determinism, and safety boundaries |
| [10-practice-questions.md](10-practice-questions.md) | 10 MCQs, 5 short-answer, 3 math problems, 2 coding exercises, 1 research discussion |
| [11-interview-questions.md](11-interview-questions.md) | 5 conceptual & architectural interview questions with rubric-grade answers |
| [12-summary-and-cheatsheet.md](12-summary-and-cheatsheet.md) | High-density revision sheet & completion checklist |
| [references.md](references.md) | Verified primary and supplementary references |

## Completion Checklist

- [ ] Read `01` through `06` and work the POMDP numerical example by hand
- [ ] Run `python3 01-agentic-ai-foundations/examples/minimal_agent.py`
- [ ] Pass `pytest 01-agentic-ai-foundations/tests/`
- [ ] Complete `10-practice-questions.md` and review `11-interview-questions.md`
- [ ] Proceed to [Module 02: Test-Time Compute Scaling](../02-test-time-compute-scaling/README.md)
