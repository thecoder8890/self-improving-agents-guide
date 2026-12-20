# Module 03 — Robust Verification & Reward Models

**Official CS329A Alignment:** Lecture 3 — *Robust Verification* (Mon Sep 29, 2025; YouTube Part 3, 1:12:59)  
**Prerequisites:** [Module 02: Test-Time Compute Scaling](../02-test-time-compute-scaling/README.md)

## Learning Objectives

After completing this module, you will be able to:
1. Quantify the **generation-verification gap** and explain why verification is the primary bottleneck in test-time scaling.
2. Contrast **Outcome Reward Models (ORMs)** [6], **Process Reward Models (PRMs)** [7], **LLM-as-a-Judge**, and **deterministic external verifiers**.
3. Derive **Math-Shepherd's** [8] automatic Monte Carlo step-level annotation (Hard Estimation vs. Soft Estimation) that eliminates human PRM labeling.
4. Explain **Weaver** (*Shrinking the Generation-Verification Gap with Weak Verifiers* [5]): weak-supervision ensembling of diverse weak verifiers distilled into a compact 400M cross-encoder.
5. Diagnose **reward hacking** and false-positive reasoning failures.
6. Implement ORM, PRM, Math-Shepherd MC estimator, and Weaver-style log-odds verifier ensembling in Python.

## Module Contents

| File | Topic |
|---|---|
| [01-conceptual-foundations.md](01-conceptual-foundations.md) | Why checking is easier than solving; ORM vs. PRM vs. External Verifiers |
| [02-detailed-explanation.md](02-detailed-explanation.md) | Cobbe '21, Lightman '23 (PRM800K), Math-Shepherd '23, and Weaver '25 |
| [03-mathematical-foundations.md](03-mathematical-foundations.md) | ORM/PRM BCE loss, MC step-value estimation, weak-verifier Dawid-Skene / log-odds aggregation |
| [04-algorithms.md](04-algorithms.md) | Automatic PRM labeling, step-product aggregation, and weak-verifier ensembling |
| [05-architecture-and-diagrams.md](05-architecture-and-diagrams.md) | Mermaid diagrams for ORM vs. PRM and Weaver distillation pipeline |
| [06-research-paper-analysis.md](06-research-paper-analysis.md) | Structured analysis of all 4 Lecture 3 papers ([5]–[8]) |
| [07-practical-implementation.md](07-practical-implementation.md) | Walkthrough of `examples/verifier_lab.py` and unit tests |
| [08-real-world-applications.md](08-real-world-applications.md) | Code/math verification, document compliance judges, distilled low-latency verifiers |
| [09-limitations-and-challenges.md](09-limitations-and-challenges.md) | Reward hacking, verifier over-optimization, distribution shift, correlated errors |
| [10-practice-questions.md](10-practice-questions.md) | 10 MCQs, 5 short-answer, 3 math problems, 2 coding exercises, 1 research discussion |
| [11-interview-questions.md](11-interview-questions.md) | 5 interview questions on PRMs, reward hacking, and verifier distillation |
| [12-summary-and-cheatsheet.md](12-summary-and-cheatsheet.md) | Quick reference equations and verifier selection guide |
| [references.md](references.md) | Verified Lecture 3 references |
