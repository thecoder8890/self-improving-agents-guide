# 06 — Research Paper Analysis (Lecture 4 — Tools & Execution Feedback)

## 1. ReAct: Synergizing Reasoning and Acting in Language Models — Yao et al. (ICLR 2023) [9]
- **Problem:** CoT hallucinates ungrounded facts; Act-only policies lack high-level planning and exception handling.
- **Methodology:** Prompt (and optionally fine-tune) LLMs to emit interleaved `Thought -> Action -> Observation` traces across QA (HotpotQA, FEVER) and interactive decision-making (ALFWorld, WebShop).
- **Author-Reported Results:** Reduced failure hallucination from 56% (CoT) to 0% (ReAct) on HotpotQA error analysis; raised true-positive grounded reasoning traces to 94% vs. 86% for CoT; outperformed Act-only baselines on ALFWorld and WebShop [9].

## 2. RLEF: Grounding Code LLMs in Execution Feedback with Reinforcement Learning — Gehring et al. (2024/2025) [10]
- **Problem:** Standard LLMs struggle to iteratively debug code over multiple turns of compiler/test feedback.
- **Methodology:** End-to-end multi-turn RL (PPO) where the model generates code, receives execution feedback on public tests for up to $T$ turns, and is rewarded at termination using hidden test cases. Observation tokens are masked out of the policy gradient loss [10].
- **Author-Reported Findings:** Substantially improves multi-turn repair efficiency on competitive programming benchmarks (CodeContests) compared to single-turn RL and inference-only repair, requiring far fewer samples to achieve high solve rates [10].
