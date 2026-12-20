# 01 — Conceptual Foundations: Automated Scientific & Algorithmic Discovery

## Beginner-Friendly Introduction
Module 09 showed how an LLM can evolve *agent scaffolds*. Module 10 scales that idea to **scientific and algorithmic discovery** itself. Two landmark systems anchor this frontier:

1. **The AI Scientist** [21] automates the entire machine-learning research lifecycle: brainstorming novel hypotheses, checking novelty against Semantic Scholar, editing training scripts and plotting results, writing a complete LaTeX conference paper, and running an automated LLM reviewer to score the manuscript.
2. **AlphaEvolve** [22] focuses on problems where quality can be measured **objectively and programmatically** (e.g., faster matrix multiplication algorithms, better data-center scheduling heuristics, tighter mathematical bounds). It pairs an ensemble of Gemini models (fast high-throughput Flash + deep-reasoning Pro) with an asynchronous evolutionary database and deterministic evaluators to evolve entire codebases via structured `SEARCH/REPLACE` diffs.

## Key Distinction: Subjective Peer Review vs. Grounded Evaluators
- **The AI Scientist** uses an LLM reviewer as its fitness signal—flexible enough for open-ended ML papers, but vulnerable to hallucinated citations, subtle experimental bugs, and persuasive-but-flawed prose.
- **AlphaEvolve** requires a programmatic evaluator $h(P) \in \mathbb{R}^m$ (e.g., exact mathematical verifier + runtime profiler). Because every candidate is checked by deterministic math or hardware simulation, AlphaEvolve eliminates hallucination at selection time.
