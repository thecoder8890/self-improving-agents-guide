# Module 02 — Test-Time Compute Scaling

**Official CS329A Alignment:** Lecture 2 — *Test-time Compute Scaling* (Fri Sep 26, 2025; YouTube Part 2, 1:03:21)  
**Prerequisites:** [Module 01: Agentic AI Foundations](../01-agentic-ai-foundations/README.md)

## Learning Objectives

After completing this module, you will be able to:
1. Explain why **inference-time (test-time) compute** constitutes a third scaling axis alongside pre-training parameters and data.
2. Distinguish **coverage (`pass@k`)** from **precision** and compute the numerically stable unbiased `pass@k` estimator.
3. Analyze the power-law scaling of repeated sampling (*Large Language Monkeys* [1] and *Schaeffer et al.* [4]).
4. Compare **parallel sampling** (Best-of-N, Self-Consistency), **sequential revision**, and **PRM-guided beam/lookahead search** (*Snell et al.* [3]).
5. Explain how **Archon** [2] searches over modular inference-time architectures (Generator, Critic, Ranker, Fuser, Verifier, Unit-Test Evaluator).
6. Implement a compute-optimal allocator and Best-of-N / Self-Consistency benchmark in Python.

## Module Contents

| File | Topic |
|---|---|
| [01-conceptual-foundations.md](01-conceptual-foundations.md) | Why asking an LLM $N$ times beats asking once; coverage vs. precision |
| [02-detailed-explanation.md](02-detailed-explanation.md) | Repeated sampling, Snell et al. compute-optimal scaling, and Archon |
| [03-mathematical-foundations.md](03-mathematical-foundations.md) | Unbiased `pass@k`, power-law failure-rate decay, FLOPs-matched trade-offs |
| [04-algorithms.md](04-algorithms.md) | Best-of-N, Self-Consistency, PRM Beam Search, and Adaptive Compute Allocation |
| [05-architecture-and-diagrams.md](05-architecture-and-diagrams.md) | Mermaid diagrams for Best-of-N, Parallel vs. Sequential scaling, and Archon layers |
| [06-research-paper-analysis.md](06-research-paper-analysis.md) | Structured analysis of all 4 Lecture 2 assigned papers ([1]–[4]) |
| [07-practical-implementation.md](07-practical-implementation.md) | Walkthrough of `examples/test_time_scaling.py` and unit tests |
| [08-real-world-applications.md](08-real-world-applications.md) | Cost-effective small-model amplification, coding, and math reasoning |
| [09-limitations-and-challenges.md](09-limitations-and-challenges.md) | Verifier plateau past ~100 samples, difficulty estimation cost, latency bounds |
| [10-practice-questions.md](10-practice-questions.md) | 10 MCQs, 5 short-answer, 3 math problems, 2 coding exercises, 1 research discussion |
| [11-interview-questions.md](11-interview-questions.md) | 5 interview questions on inference scaling & FLOPs trade-offs |
| [12-summary-and-cheatsheet.md](12-summary-and-cheatsheet.md) | Quick reference equations and decision rules |
| [references.md](references.md) | Verified Lecture 2 references |
