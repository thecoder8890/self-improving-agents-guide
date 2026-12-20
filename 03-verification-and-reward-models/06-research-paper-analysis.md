# 06 — Research Paper Analysis (Lecture 3)

## 1. Training Verifiers to Solve Math Word Problems — Cobbe et al. (2021) [6]
- **Contribution:** Introduced GSM8K and showed that separate generator + verifier architectures outperform pure fine-tuning and scale more favorably with training data. Demonstrated that token-level verification + joint LM loss improves verifier discrimination [6].

## 2. Let's Verify Step by Step — Lightman et al. (2023) [7]
- **Contribution:** Released PRM800K (800k step-level human labels across 75k GPT-4 solutions) and proved that Process Reward Models substantially outperform Outcome Reward Models on MATH Best-of-N selection while discouraging lucky flawed reasoning [7].

## 3. Math-Shepherd — Wang et al. (2023) [8]
- **Contribution:** Replaced costly human step annotations with automated Monte Carlo rollout estimation (Hard & Soft Estimation), enabling scalable PRM training for both Best-of-256 verification and step-level PPO reinforcement learning [8].

## 4. Shrinking the Generation-Verification Gap with Weak Verifiers — Saad-Falcon et al. (NeurIPS 2025) [5]
- **Contribution:** Introduced **Weaver**, a weak-supervision framework aggregating multiple weak verifiers to shrink the generation-verification gap (matching gains comparable to GPT-4o $\to$ o3-mini: 69.0% vs. 86.7%), and showed the ensemble can be distilled into a compact 400M cross-encoder for efficient deployment [5].
