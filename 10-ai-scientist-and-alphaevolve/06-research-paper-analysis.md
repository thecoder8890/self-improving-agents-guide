# 06 — Research Paper Analysis

## 1. The AI Scientist (Lu et al., 2024) [21]
- **Link:** `https://arxiv.org/abs/2408.06292`
- **Key Achievement:** Demonstrated end-to-end automated ML research—from ideation to LaTeX paper and simulated peer review—at roughly \$15 per generated paper across diffusion modeling, language modeling, and grokking templates.
- **Strengths:** Proved that automated LLM reviewers can approximate human conference review variance when calibrated with few-shot rubrics and reflection; showed full-loop autonomy.
- **Limitations:** Occasional coding/plotting mistakes, overclaiming in prose, citation errors, and risk of flooding peer review with low-effort AI-generated manuscripts if misused.

## 2. AlphaEvolve (Novikov et al., Google DeepMind, 2025) [22]
- **Link:** `https://arxiv.org/abs/2506.13131`
- **Key Achievement:** Improved upon Strassen's 1969 algorithm for $4 \times 4$ complex-valued matrix multiplication (finding a 48-multiplication algorithm vs. Strassen's 49), improved over 50 open mathematical bounds (including the kissing number in 11 dimensions), recovered 0.7% of Google's worldwide data-center compute via an evolved Borg scheduling heuristic, accelerated a key Gemini FlashAttention/matmul kernel by 23% (1% overall Gemini training speedup), and simplified a TPU arithmetic circuit.
- **Why It Succeeded:** Deterministic, ungameable evaluators + whole-file diff evolution + fast/frontier LLM ensemble + asynchronous MAP-Elites database.
