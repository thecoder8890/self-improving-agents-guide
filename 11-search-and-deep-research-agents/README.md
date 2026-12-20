# Module 11: Self-Improvement with Search & Deep Research Agents

**Official CS329A Mapping:** Lecture 8 — *Self improvement with Search & Deep Research Agents* (Fri Oct 17, 2025; Public YouTube Part 7)
**Required Readings:**
- [23] Li et al. (DeepMind, 2022) — *Competition-Level Code Generation with AlphaCode* (`https://arxiv.org/abs/2203.07814`)
- [24] Google DeepMind (2023) — *AlphaCode 2 Technical Report* (`https://storage.googleapis.com/deepmind-media/AlphaCode2/AlphaCode2_Tech_Report.pdf`)
- [25] Li et al. (2025) — *Search-o1: Agentic Search-Enhanced Large Reasoning Models* (`https://arxiv.org/abs/2501.05366`)
**Prerequisites:** [Module 02](../02-test-time-compute-scaling/README.md), [Module 04](../04-tool-use-react-and-rlef/README.md)

## Learning Objectives
1. Explain how **AlphaCode** [23] and **AlphaCode 2** [24] combine massive sampling ($10^5$–$10^6$ candidates), execution filtering, **behavioral clustering**, and learned scoring models to solve competition programming problems.
2. Formulate **Search-o1** [25]: interleaving long-horizon reasoning chains with dynamic agentic retrieval and a **Reason-in-Documents** synthesis module that prevents noisy retrieved pages from derailing chain-of-thought.
3. Derive behavioral clustering selection probabilities and retrieval-augmented reasoning stopping criteria.
4. Implement an offline behavioral clustering + Search-o1 agentic retrieval lab (`examples/search_deep_research_lab.py`).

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
