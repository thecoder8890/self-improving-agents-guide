# Module 07 — Self-Training & STaR

**Official CS329A Alignment:** Lecture 6 — *Train Time Scaling/Scaling RL* (Fri Oct 10, 2025; YouTube Part 6, 1:12:39)  
**Prerequisites:** [Module 03](../03-verification-and-reward-models/README.md), [Module 06](../06-multi-step-reasoning-and-planning/README.md)

## Learning Objectives

After completing this module, you will be able to:
1. Explain **rejection sampling fine-tuning** and why training on verified self-generated reasoning traces unlocks train-time self-improvement without human-written rationales.
2. Trace the complete **STaR (Self-Taught Reasoner)** [17] loop, including **rationalization** (providing the ground-truth answer as a hint to recover rationales on failed problems).
3. Formulate STaR mathematically as an Expectation-Maximization / reward-weighted policy gradient approximation.
4. Diagnose **diversity collapse**, spurious rationales, and when to graduate from STaR (filtered SFT) to full online RL (GRPO/DAPO in Module 08).
5. Implement and unit-test an iterative STaR bootstrapping simulator offline.

## Module Contents

| File | Topic |
|---|---|
| [01-conceptual-foundations.md](01-conceptual-foundations.md) | Intuitive introduction to bootstrapping reasoning from sparse answer labels |
| [02-detailed-explanation.md](02-detailed-explanation.md) | STaR outer loop, rationalization, base-model re-initialization, and connection to ReST/RFT |
| [03-mathematical-foundations.md](03-mathematical-foundations.md) | Policy-gradient equivalence of rejection sampling, variance reduction, and worked numerical example |
| [04-algorithms.md](04-algorithms.md) | STaR algorithm pseudocode, edge cases, and failure scenarios |
| [05-architecture-and-diagrams.md](05-architecture-and-diagrams.md) | Mermaid diagram of the STaR generate-filter-rationalize-finetune loop |
| [06-research-paper-analysis.md](06-research-paper-analysis.md) | Structured analysis of Zelikman et al. (STaR, NeurIPS 2022) [17] |
| [07-practical-implementation.md](07-practical-implementation.md) | Walkthrough of `examples/star_bootstrap_lab.py` and unit tests |
| [08-real-world-applications.md](08-real-world-applications.md) | Synthetic reasoning distillation, domain adaptation, and cold-start SFT before RL |
| [09-limitations-and-challenges.md](09-limitations-and-challenges.md) | Spurious rationales, lack of negative gradients, and distribution collapse |
| [10-practice-questions.md](10-practice-questions.md) | 10 MCQs, 5 short-answer, 3 math problems, 2 coding exercises, 1 research discussion |
| [11-interview-questions.md](11-interview-questions.md) | 5 interview questions on STaR, rationalization, and SFT vs. RL |
| [12-summary-and-cheatsheet.md](12-summary-and-cheatsheet.md) | Quick reference equations and operational checklist |
| [references.md](references.md) | Verified Lecture 6 (STaR) references |
