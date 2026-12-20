# 02 — Detailed Theoretical Explanation

## 1. Outcome Supervision & Token-Level Verifiers (Cobbe et al., 2021) [6]

Cobbe et al. introduced **GSM8K** and demonstrated that training a separate **verifier** to rank 100 sampled solutions outperforms pure supervised fine-tuning—and scales far better with dataset size [6]. Key architectural findings:
- **Joint Objective:** Training the verifier jointly with a language-modeling loss alongside the scalar verification MSE/BCE loss strictly improves discrimination.
- **Generator–Verifier Size Asymmetry:** A large generator paired with a smaller verifier substantially outperforms a small generator paired with a large verifier [6].
- **False-Positive Trap:** Because ORM training labels depend only on final-answer correctness, solutions that reach the right number through broken arithmetic receive positive labels.

## 2. Process Supervision: *Let's Verify Step by Step* (Lightman et al., 2023) [7]

Lightman et al. trained a **Process Reward Model (PRM)** on **PRM800K**—800,000 human step-level labels (`positive`, `neutral`, `negative`) across 75,000 GPT-4 solutions on MATH [7].
- **Core Result:** Process supervision decisively outperforms outcome supervision in Best-of-N selection on challenging MATH problems and reduces *alignment tax* because the model cannot be rewarded for lucky wrong reasoning.
- **Aggregation:** To score a full solution of $K$ steps, multiply step correctness probabilities ($\prod_{i=1}^K r_{s_i}$) or take the minimum step score ($\min_i r_{s_i}$)—ensuring a single catastrophic error sinks the whole candidate.

## 3. Eliminating Human Annotations: *Math-Shepherd* (Wang et al., 2023) [8]

Human step labeling at PRM800K scale is prohibitively expensive. **Math-Shepherd** defines the quality of intermediate step $s_i$ operationally: **a step is good if a completion policy can reach the correct final answer $a^*$ starting from $s_i$** [8].
- Sample $N$ Monte Carlo completions from step $s_i$ and check whether their final answers equal $a^*$:
  - **Hard Estimation (HE):** $y_{s_i}^{\text{HE}} = 1$ if *at least one* rollout reaches $a^*$, else $0$.
  - **Soft Estimation (SE):** $y_{s_i}^{\text{SE}} = \frac{1}{N} \sum_{j=1}^N \mathbb{I}(a_j = a^*)$ (empirical probability of success from $s_i$).
- Math-Shepherd uses this auto-labeled PRM both for Best-of-256 verification and as dense step rewards in PPO RL [8].

## 4. Shrinking the Gap with Weak Verifiers: *Weaver* (Saad-Falcon et al., 2025) [5]

In *Shrinking the Generation-Verification Gap with Weak Verifiers* (NeurIPS 2025), Saad-Falcon et al. show that individual reward models and LLM judges exhibit complementary error profiles. **Weaver** treats multiple weak verifiers (open-source RMs, small LLM judges) as noisy labeling functions under a **weak supervision** latent-variable model:
- It estimates each verifier's reliability (accuracy/precision) without ground-truth test labels and computes an optimal weighted combination of their scores.
- This ensemble dramatically closes the generation-verification gap (mirroring the jump from GPT-4o to o3-mini, 69.0% vs. 86.7% on reasoning tasks) [5].
- To eliminate multi-verifier inference overhead, Weaver **distills** the ensemble's combined scores into a single **400M-parameter cross-encoder**, preserving verification accuracy at a fraction of the compute cost [5].
