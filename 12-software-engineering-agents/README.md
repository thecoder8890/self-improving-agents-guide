# Module 12: Agentic Frameworks for Software Engineering

**Official CS329A Mapping:** Lecture 13 — *Agentic Frameworks for Software Engineering* (Mon Nov 3, 2025)
**Required Readings:**
- [26] Ehrlich, Brown et al. (2025) — *CodeMonkeys: Scaling Test-Time Compute for Software Engineering* (`https://arxiv.org/abs/2501.14723`)
- [27] Ouyang et al. (2025) — *KernelBench: Can LLMs Write Efficient GPU Kernels?* (`https://arxiv.org/abs/2502.10517`)
- [28] Wei et al. (2024) — *LLM Optimizers via Agent-System Interfaces* (`https://arxiv.org/abs/2410.15625`)
**Prerequisites:** [Module 04](../04-tool-use-react-and-rlef/README.md), [Module 11](../11-search-and-deep-research-agents/README.md)

## Learning Objectives
1. Analyze how **CodeMonkeys** [26] scales **both serial (multi-turn iterative editing)** and **parallel (multi-trajectory)** test-time compute on SWE-bench, using generated tests to select winning patches.
2. Derive the **`fast_p`** performance-and-correctness metric from **KernelBench** [27] and explain why GPU kernel synthesis is a canonical self-improvement benchmark.
3. Explain **Agent-System Interfaces** (Wei et al. [28]) and how structured execution traces, auto-generated guidelines, and clean tool abstractions accelerate autonomous software optimization.
4. Implement an offline multi-candidate patch + generated-test voting + `fast_p` evaluator lab (`examples/swe_agent_lab.py`).

## Module Map
- [01-conceptual-foundations.md](./01-conceptual-foundations.md)
- [02-detailed-explanation.md](./02-detailed-explanation.md)
- [03-mathematical-foundations.md](./03-mathematical-foundations.md)
- [04-algorithms.md](./04-algorithms.md)
- [05-architecture-and-diagrams.md](./05-architecture-and-diagrams.md)
- [06-research-paper-analysis.md](./06-research-paper-analysis.md)
- [07-practical-implementation.md](./07-practical-implementation.md)
- [08-real-world-applications.md](./08-real-world-applications.md)
- [09-limitations-and-challenges.md](./09-limitations-and-challenges.md)
- [10-practice-questions.md](./10-practice-questions.md)
- [11-interview-questions.md](./11-interview-questions.md)
- [12-summary-and-cheatsheet.md](./12-summary-and-cheatsheet.md)
- [references.md](./references.md)
