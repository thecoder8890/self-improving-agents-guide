# Module 09: Open-Ended Evolution & Automated Design of Agentic Systems (ADAS)

**Official CS329A Mapping:** Lecture 7 — *Open-Ended Evolution of Self-Improving Agents* (Mon Oct 13, 2025)
**Required Reading:** [20] Hu, Lu & Clune (ICLR 2025) — *Automated Design of Agentic Systems* (`https://arxiv.org/abs/2408.08435`)
**Prerequisites:** [Module 06](../06-multi-step-reasoning-and-planning/README.md), [Module 08](../08-train-time-rl-scaling-grpo-dapo/README.md)

## Learning Objectives
1. Explain why hand-crafting agentic workflows (Chain-of-Thought, Self-Consistency, Debate, Reflexion) hits a human engineering bottleneck and why searching over **Turing-complete code** unlocks open-ended discovery.
2. Formulate **Automated Design of Agentic Systems (ADAS)** and its core algorithm **Meta Agent Search** [20].
3. Derive quality-diversity objectives (**MAP-Elites**) and archive-conditioned evolutionary mutation over program space.
4. Implement an offline evolutionary workflow-search lab with archive conditioning, novelty filtering, and deterministic fitness evaluation (`examples/adas_evolution_lab.py`).
5. Analyze transferability of evolved agent architectures across domains and models, plus sandboxing and reward-hacking risks.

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
