# Module 05 — Constitutional AI & RLAIF

**Official CS329A Alignment:** Lecture 4 — *Learning from Feedback with Tools/Code* (Fri Oct 3, 2025; YouTube Part 4, 1:11:13)  
**Prerequisites:** [Module 04: Tool Use, ReAct & RLEF](../04-tool-use-react-and-rlef/README.md)

## Learning Objectives

After completing this module, you will be able to:
1. Explain how **Constitutional AI (CAI)** [11] replaces costly human harmfulness annotations with explicit natural-language **constitutional principles** and AI self-critique.
2. Trace the two-stage CAI pipeline: **Supervised Learning (SL-CAI)** via iterative critique-and-revision, followed by **Reinforcement Learning from AI Feedback (RL-CAI / RLAIF)**.
3. Derive the Bradley-Terry preference modeling loss used to train the AI Preference Model (PM) from pairwise AI comparisons.
4. Compare **RLHF** vs. **RLAIF** across scalability, transparency, annotator cost, Pareto helpfulness-harmlessness trade-offs, and model-collapse risks.
5. Implement and test a deterministic multi-principle critique-revision and pairwise AI preference pipeline offline.

## Module Contents

| File | Topic |
|---|---|
| [01-conceptual-foundations.md](01-conceptual-foundations.md) | Intuitive introduction to AI constitutions, critique-revision, and RLAIF |
| [02-detailed-explanation.md](02-detailed-explanation.md) | Deep dive into SL-CAI, RL-CAI, principle ensembling, and helpfulness-harmlessness Pareto trade-offs |
| [03-mathematical-foundations.md](03-mathematical-foundations.md) | Bradley-Terry preference loss, soft-label log-prob extraction, and KL-regularized PPO |
| [04-algorithms.md](04-algorithms.md) | SL-CAI critique-revision loop and RL-CAI pairwise preference generation |
| [05-architecture-and-diagrams.md](05-architecture-and-diagrams.md) | Mermaid diagrams for the 2-stage CAI pipeline and RLHF vs. RLAIF comparison |
| [06-research-paper-analysis.md](06-research-paper-analysis.md) | Structured analysis of Bai et al. (2022) [11] |
| [07-practical-implementation.md](07-practical-implementation.md) | Walkthrough of `examples/cai_pipeline.py` and unit tests |
| [08-real-world-applications.md](08-real-world-applications.md) | Safety alignment, enterprise policy compliance, and domain-specific rubric enforcement |
| [09-limitations-and-challenges.md](09-limitations-and-challenges.md) | Small-model collapse, subtle principle conflicts, sycophancy, and evasive refusals |
| [10-practice-questions.md](10-practice-questions.md) | 10 MCQs, 5 short-answer, 3 math problems, 2 coding exercises, 1 research discussion |
| [11-interview-questions.md](11-interview-questions.md) | 5 interview questions on RLAIF, constitutions, and alignment trade-offs |
| [12-summary-and-cheatsheet.md](12-summary-and-cheatsheet.md) | Quick reference equations and operational checklist |
| [references.md](references.md) | Verified Lecture 4 (CAI) references |
