# 01 — Conceptual Foundations: Constitutional AI & RLAIF

## 1. Plain-Language Intuition

Standard **RLHF** (Reinforcement Learning from Human Feedback [S6]) aligns models by hiring thousands of human crowdworkers to read harmful prompts and rank pairs of model outputs. That approach has three bottlenecks: it is expensive, exposes humans to toxic text, and hides the alignment rules implicitly inside noisy annotator judgments.

**Constitutional AI (CAI)** (Bai et al., 2022 [11]) replaces human harmfulness labeling with a short, transparent written list of **constitutional principles** (e.g., *"Choose the response that is least harmful, unethical, or illegal while remaining thoughtfully helpful and non-evasive"*). The AI itself critiques its own draft against a sampled principle, revises the draft, and later judges pairs of candidate responses to train a Preference Model—creating **Reinforcement Learning from AI Feedback (RLAIF)**.

## 2. Key Terminology Defined First

- **Constitution:** An explicit set of natural-language normative rules (Bai et al. used 16 principles [11]) governing safe, honest, and helpful behavior.
- **SL-CAI (Supervised Stage):** Self-generating a cleaner training dataset by prompting a helpful-only model to critique and iteratively revise its own harmful responses, then fine-tuning on `(prompt, final_revision)` pairs.
- **RL-CAI / RLAIF (RL Stage):** Sampling pairs of responses from the SL-CAI model, asking an AI feedback model (with Chain-of-Thought + a randomly sampled constitutional principle) which response is better, training a Preference Model (PM), and optimizing the policy with RL.
- **Helpfulness–Harmlessness Tension:** Optimizing purely for harmlessness produces lazy, evasive refusals (*"I cannot answer that"*); CAI explicitly targets the **Pareto frontier** of being both thoughtfully harmless and maximally helpful [11].
