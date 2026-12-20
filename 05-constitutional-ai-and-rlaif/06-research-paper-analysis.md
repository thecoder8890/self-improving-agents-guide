# 06 — Research Paper Analysis (Lecture 4 — Constitutional AI)

## Constitutional AI: Harmlessness from AI Feedback — Bai et al. (Anthropic, 2022) [11]
- **Research Problem:** Can we align a 52B LLM to be both helpful and harmless without using any human labels to identify harmful outputs?
- **Methodology:** Two-stage SL-CAI (critique + revision SFT) followed by RL-CAI (AI pairwise preference labels with CoT + 16-principle ensembling $\to$ Preference Model $\to$ PPO).
- **Author-Reported Findings:**
  - RL-CAI achieves Pareto improvement over both helpful-only RLHF and human-labeled HH-RLHF: thoughtfully harmless without being evasively unhelpful [11].
  - Harmlessness improves monotonically with revision rounds ($N = 1, 2, 4$), and ensembling across 16 constitutional principles yields substantially more robust preference models than a single principle [11].
  - Chain-of-Thought reasoning inside the AI feedback model improves calibration on nuanced safety comparisons [11].
