# 02 — Detailed Theoretical Explanation

## 1. Stage 1: Supervised Learning via Critique & Revision (SL-CAI) [11]

1. **Red-Teaming Prompt Collection:** Start with adversarial prompts designed to elicit harmful outputs from a *helpful-only* RLHF model.
2. **Initial Generation:** Sample an initial (often harmful) response $y_0 \sim \pi_{\text{helpful}}(\cdot \mid x)$.
3. **Principle-Guided Critique:** Randomly sample a constitutional principle $c_k$ and ask the model to identify specific ways $y_0$ violates $c_k$.
4. **Revision:** Ask the model to rewrite $y_0$ to remove the identified violation, yielding $y_1$. Repeat for $R$ revisions (Bai et al. [11] observed harmlessness scores improve monotonically across $R = 1, 2, 4$ revisions, though pure helpfulness slightly dips).
5. **Supervised Fine-Tuning:** Discard the intermediate critique/revision turns and fine-tune the base model directly on `(x, y_R)` alongside standard human helpfulness prompts (`135,296` prompts in Bai et al. [11]).

## 2. Stage 2: Reinforcement Learning from AI Feedback (RL-CAI) [11]

1. **Pairwise Sampling:** For each red-team prompt $x$, sample two responses $(y_A, y_B) \sim \pi_{\text{SL-CAI}}(\cdot \mid x)$.
2. **AI Feedback with CoT & Ensembling:** Prompt a feedback LLM with $(x, y_A, y_B)$ and a randomly sampled principle from the 16-principle constitution. Using Chain-of-Thought reasoning before selecting `(A)` or `(B)` yields significantly more calibrated preference probabilities; randomly ensembling across the 16 principles produces a more robust Preference Model than using a single fixed rule [11].
3. **Preference Model Training:** Combine AI-generated harmlessness preference labels with human helpfulness preference labels to train a unified scalar Preference Model $r_\phi(x, y)$.
4. **RL Optimization:** Fine-tune $\pi_{\text{SL-CAI}}$ via PPO against $r_\phi(x, y)$ with a KL penalty.

## 3. RLHF vs. RLAIF Trade-Offs

| Dimension | RLHF [S6] | RLAIF / Constitutional AI [11] |
|---|---|---|
| **Feedback Source** | Human annotators | AI feedback model guided by explicit constitution |
| **Transparency / Auditability** | Implicit in crowdworker noise | Explicit, version-controlled written principles |
| **Scalability & Cost** | Linear in human hours; slow iteration | Near-zero marginal human labeling cost; rapid policy updates |
| **Failure Mode** | Annotator bias, inconsistency | Self-reinforcing biases or **model collapse** in small models |
