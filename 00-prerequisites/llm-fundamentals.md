# LLM Fundamentals & Decoding

## 1. The Three Lifecycle Stages of an LLM

1. **Pre-training:** Next-token prediction on trillions of web, code, and book tokens. Builds broad world knowledge and in-context learning.
2. **Post-training (SFT + Preference/RL Alignment):** Supervised Fine-Tuning (SFT) teaches instruction following and formatting; RLHF, RLAIF (Constitutional AI), and RL with Verifiable Rewards (GRPO, DAPO, RLEF) optimize reasoning, tool use, and safety.
3. **Inference (Test-Time Compute):** Historically treated as a single greedy forward pass, CS329A treats inference as a full **search and optimization stage** using repeated sampling, verifiers, tree search, and environment feedback.

## 2. Decoding Strategies & Sampling Diversity

Given raw logits $z \in \mathbb{R}^{|\mathcal{V}|}$ at step $t$, temperature $\tau > 0$ rescales the distribution before softmax:

$$P(y_t = v \mid x, y_{<t}) = \frac{\exp(z_v / \tau)}{\sum_{v' \in \mathcal{V}} \exp(z_{v'} / \tau)}$$

- **Greedy Decoding ($\tau \to 0$):** Always picks $\arg\max_v z_v$. Deterministic, low variance, poor for Best-of-N or RL exploration because all samples collapse to the same trajectory.
- **Temperature Sampling ($\tau \in [0.6, 1.0]$):** Flattens the distribution to explore alternative reasoning paths. Essential for **Large Language Monkeys** [1], **Self-Consistency** [S4], and **GRPO** [18] rollouts.
- **Top-$k$ & Nucleus (Top-$p$) Sampling:** Truncates the tail of low-probability tokens so exploration remains coherent while avoiding catastrophic syntax errors.

### Numerical Example: Temperature Effect on Entropy

Suppose 3 candidate tokens have logits $z = [3.0, 2.0, 0.5]$:
- At $\tau = 0.5$: scaled logits $[6.0, 4.0, 1.0] \implies P \approx [0.876, 0.118, 0.006]$ (sharp, low entropy $H \approx 0.40$ nats).
- At $\tau = 1.0$: scaled logits $[3.0, 2.0, 0.5] \implies P \approx [0.690, 0.254, 0.056]$ (balanced, $H \approx 0.76$ nats).
- At $\tau = 2.0$: scaled logits $[1.5, 1.0, 0.25] \implies P \approx [0.528, 0.320, 0.151]$ (diverse, $H \approx 0.99$ nats).

## 3. Chain-of-Thought (CoT) as Test-Time Computation

Prompting or training an LLM to emit intermediate reasoning tokens $z = (z_1, \dots, z_m)$ before the final answer $a$ expands the effective computation per problem [S3]:

$$P(a \mid x) = \sum_{z} P(a \mid x, z)\, P(z \mid x)$$

Rather than forcing a fixed number of Transformer layers to compute a multi-step proof in one forward pass, CoT allocates variable compute proportional to problem difficulty—and creates an inspectable trace that **Process Reward Models (PRMs)** [7] and **Step-Wise RL (SWiRL)** [12] can verify step by step.

---
Next: [Reinforcement Learning Essentials](reinforcement-learning.md)
