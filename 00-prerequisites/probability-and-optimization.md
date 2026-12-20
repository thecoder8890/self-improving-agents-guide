# Probability & Optimization

## 1. Cross-Entropy & Reward Model Training

Outcome Reward Models (ORMs) [6] and Process Reward Models (PRMs) [7] are trained as binary classifiers predicting correctness $y \in \{0, 1\}$ with sigmoid probability $\hat{p} = \sigma(s_\phi(x, \text{sol}))$:

$$\mathcal{L}_{\text{BCE}}(\phi) = -\Big[y \log \hat{p} + (1 - y) \log(1 - \hat{p})\Big]$$

- **Numerical Example:** If ground truth $y = 1$ and the verifier predicts $\hat{p} = 0.8$, $\mathcal{L}_{\text{BCE}} = -\ln(0.8) \approx 0.223$. If it mistakenly predicts $\hat{p} = 0.1$, $\mathcal{L}_{\text{BCE}} = -\ln(0.1) \approx 2.303$ (a $10\times$ larger penalty).

## 2. Bradley-Terry Preference Modeling (RLHF / RLAIF)

In Constitutional AI [11] and RLHF [S6], rather than absolute labels, we observe pairwise preferences $y_w \succ y_l$ (winner preferred over loser) for prompt $x$:

$$P(y_w \succ y_l \mid x) = \sigma\!\big(r_\phi(x, y_w) - r_\phi(x, y_l)\big) = \frac{1}{1 + \exp\big(-(r_\phi(x, y_w) - r_\phi(x, y_l))\big)}$$

Training minimizes $-\log \sigma(r_\phi(x, y_w) - r_\phi(x, y_l))$.

## 3. Kullback-Leibler (KL) Divergence

For discrete distributions $P$ and $Q$ over the same support:

$$D_{\text{KL}}(P \,\|\, Q) = \sum_{x} P(x) \log \frac{P(x)}{Q(x)} \ge 0$$

- **Asymmetry:** $D_{\text{KL}}(\pi_\theta \,\|\, \pi_{\text{ref}})$ (reverse KL, mode-seeking) penalizes $\pi_\theta$ wherever it puts probability mass on tokens that $\pi_{\text{ref}}$ considers unlikely.
- **Unbiased Low-Variance Estimator (Schulman / GRPO [18]):** Rather than computing the exact sum over all $|\mathcal{V}|$ tokens, GRPO estimates per-token KL using the strictly non-negative estimator:

$$\hat{D}_{\text{KL}}(\pi_\theta \,\|\, \pi_{\text{ref}}) = \frac{\pi_{\text{ref}}(y_t \mid x, y_{<t})}{\pi_\theta(y_t \mid x, y_{<t})} - \log \frac{\pi_{\text{ref}}(y_t \mid x, y_{<t})}{\pi_\theta(y_t \mid x, y_{<t})} - 1 \ge 0$$

### Numerical Verification

Let $\rho = \pi_{\text{ref}} / \pi_\theta = 0.5$:
$$\hat{D}_{\text{KL}} = 0.5 - \ln(0.5) - 1 = 0.5 - (-0.6931) - 1 = 0.1931 > 0$$
When $\pi_\theta = \pi_{\text{ref}}$ ($\rho = 1$), $\hat{D}_{\text{KL}} = 1 - 0 - 1 = 0$.

## 4. Importance Sampling

When evaluating an expectation under a target policy $\pi_\theta$ using samples drawn from an older behavior policy $\pi_{\theta_{\text{old}}}$:

$$\mathbb{E}_{y \sim \pi_\theta}[f(y)] = \mathbb{E}_{y \sim \pi_{\theta_{\text{old}}}}\!\left[\frac{\pi_\theta(y)}{\pi_{\theta_{\text{old}}}(y)}\, f(y)\right]$$

Importance sampling enables multiple mini-batch gradient steps per rollout batch in PPO, GRPO, and DAPO—provided the ratio $\frac{\pi_\theta}{\pi_{\theta_{\text{old}}}}$ stays bounded via clipping.

## 5. Unbiased `pass@k` Estimator

Given $n$ independent samples for a problem of which $c$ pass the verifier, the unbiased estimator of `pass@k` ($k \le n$) [S7][1] is:

$$\widehat{\text{pass}@k} = 1 - \frac{\binom{n - c}{k}}{\binom{n}{k}}$$

- **Why not $1 - (1 - c/n)^k$?** The naive plug-in estimator is biased for finite $n$. Computing $1 - \prod_{i=0}^{k-1}\frac{n - c - i}{n - i}$ is both exact and numerically stable.

---
Next: [LLM API Fundamentals & Tool Schemas](llm-api-fundamentals.md)
