# 06 — Research Paper Analysis (Lecture 2)

> Dedicated 22-section reading notes for individual papers are maintained in [`research-papers/research-notes/`](../research-papers/research-notes/). Below is the module-level synthesis of all four Lecture 2 readings.

## 1. Large Language Monkeys — Brown et al. (2024) [1]
- **Core Question:** How does coverage (`pass@k`) scale as we draw up to $k = 10{,}000$ independent samples across coding, math, and formal proofs?
- **Author-Reported Findings:** Coverage increases smoothly (often log-linearly) with $k$ across model families (70M–70B). On SWE-bench Lite, DeepSeek-Coder-V2-Instruct rose from **15.9% (`pass@1`) to 56% (`pass@250`)** [1]. However, without automatic verifiers, majority voting and reward models plateau beyond ~100 samples, exposing the **generation-verification gap**.

## 2. Archon — Saad-Falcon et al. (2024 / ICML 2025) [2]
- **Core Question:** Can we automate the design of multi-LLM inference-time pipelines rather than hand-tuning Best-of-N or Mixture-of-Agents?
- **Author-Reported Findings:** Framing inference pipelines as constrained layered compositions of 7 modular operators (Generator, Critic, Ranker, Fuser, Verifier, Unit-Test Generator/Evaluator), Archon's automated search surpasses single-call all-source LLMs by **11.2 percentage points** on average using open-source LLMs under `Pass@1` without golden unit tests [2].

## 3. Scaling LLM Test-Time Compute Optimally — Snell et al. (2024) [3]
- **Core Question:** Given a fixed test-time FLOPs budget, how should we allocate compute across revision vs. PRM search, and when does test-time compute beat scaling model parameters?
- **Author-Reported Findings:** Optimal allocation depends sharply on prompt difficulty. In a FLOPs-matched evaluation on MATH, compute-optimal test-time scaling enables a smaller model to outperform a **14× larger** model on problems where the smaller model has non-trivial base accuracy [3].

## 4. How Do Large Language Monkeys Get Their Power (Laws)? — Schaeffer et al. (2025) [4]
- **Core Question:** What mathematical mechanism causes dataset-level `pass@k` curves to follow power laws?
- **Key Insight:** Averaging exponential single-problem failure curves $(1 - p_i)^k$ over a continuous distribution of problem difficulties yields a macro-level power law, enabling predictive scaling laws for inference-time evaluations [4].
