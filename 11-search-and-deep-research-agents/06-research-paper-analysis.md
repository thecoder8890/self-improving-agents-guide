# 06 — Research Paper Analysis

## 1. AlphaCode (Li et al., 2022) [23] & AlphaCode 2 (DeepMind, 2023) [24]
- **Core Insight:** Code generation has a massive **generation-verification gap**; sampling at massive scale ($10^6$) produces correct solutions, and **behavioral clustering** turns noisy execution outputs into a strong consensus signal.
- **AlphaCode 2 Leap:** Upgrading the base model to Gemini Pro and adding a learned cluster/candidate scoring model boosted Codeforces performance from top 54.3% to top 15% (85th percentile), solving nearly twice as many problems as AlphaCode 1 [24].

## 2. Search-o1 (Li et al., 2025) [25]
- **Link:** `https://arxiv.org/abs/2501.05366`
- **Core Insight:** Naive RAG hurts long-CoT reasoning models because raw noisy passages derail multi-step logic. Adding **agentic search triggers** plus the **Reason-in-Documents (RiD)** distillation module lets LRMs retrieve on demand across multi-hop scientific, math, and open-domain QA benchmarks (GPQA, HotpotQA, 2WikiMultihopQA, Bamboogle) without degrading reasoning coherence.
