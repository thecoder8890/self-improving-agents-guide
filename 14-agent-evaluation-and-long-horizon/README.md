# Module 14: Agentic Evaluations & Long-Horizon Tasks

**Official CS329A Mapping:** Lecture 17 — *Agentic Evaluations & Long-Horizon Tasks* (Mon Nov 17, 2025; Public YouTube Part 8)
**Required Readings:**
- [32] Kwa et al. / METR (2025) — *Measuring AI Ability to Complete Long Tasks* (`https://arxiv.org/abs/2503.14499`)
- [33] Patwardhan et al. / OpenAI (2025) — *GDPval: Evaluating AI Model Performance on Real-World Economically Valuable Tasks* (`https://arxiv.org/abs/2510.04374`)
- [34] Patel et al. (2025) — *DeepScholar-Bench: A Live Benchmark and Automated Evaluation for Generative Research Synthesis* (`https://arxiv.org/abs/2508.20033`)
**Prerequisites:** Modules `02`–`13`

## Learning Objectives
1. Explain why static, short-horizon multiple-choice benchmarks saturate and fail to measure real-world autonomous agents.
2. Derive **METR's 50%-task-completion time horizon** ($H_{50}$) [32] using logistic regression over human task duration and analyze its empirical exponential doubling trend (~7 months).
3. Analyze **GDPval** [33] (real-world economically valuable deliverables across 44 occupations graded by domain experts) and **DeepScholar-Bench** [34] (live, contamination-free research synthesis evaluation across Knowledge Synthesis, Retrieval Quality, and Verifiability).
4. Compute core production agent metrics: `pass@k`, `pass^k` (reliability), cost-per-solved-task, and horizon-adjusted success curves (`examples/agent_eval_lab.py`).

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
