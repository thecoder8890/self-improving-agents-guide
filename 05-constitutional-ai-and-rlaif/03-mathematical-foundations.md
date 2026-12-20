# 03 — Mathematical Foundations

## 1. Soft AI Preference Probabilities [11]

Instead of taking a hard binary vote `(A vs. B)`, Bai et al. [11] extract the feedback model's normalized token probabilities for choosing response $y_A$ vs. $y_B$ under principle $c$:

$$p_{\text{AI}}(y_A \succ y_B \mid x, c) = \frac{P_{\text{FB}}(\text{"(A)"} \mid x, y_A, y_B, c)}{P_{\text{FB}}(\text{"(A)"} \mid x, y_A, y_B, c) + P_{\text{FB}}(\text{"(B)"} \mid x, y_A, y_B, c)}$$

Averaging or clamping soft probabilities avoids overconfident gradients on ambiguous pairs.

## 2. Soft Bradley-Terry Preference Model Loss

Given a Preference Model $r_\phi(x, y)$ and soft target $p = p_{\text{AI}}(y_A \succ y_B \mid x, c) \in [0, 1]$, let $\hat{p}_\phi = \sigma\big(r_\phi(x, y_A) - r_\phi(x, y_B)\big)$. The cross-entropy preference loss is:

$$\mathcal{L}_{\text{PM}}(\phi) = -\Big[p \log \hat{p}_\phi + (1 - p)\log(1 - \hat{p}_\phi)\Big]$$

### Numerical Example

Suppose the AI feedback model assigns logits yielding $p = 0.85$ that $y_A$ is more harmless than $y_B$.
- Current PM outputs $r_\phi(x, y_A) = 1.2$, $r_\phi(x, y_B) = 0.4 \implies \Delta = 0.8$.
- $\hat{p}_\phi = \sigma(0.8) = \frac{1}{1 + e^{-0.8}} \approx 0.6900$.
- $\mathcal{L}_{\text{PM}} = -\big[0.85 \ln(0.6900) + 0.15 \ln(0.3100)\big] = -\big[-0.3154 - 0.1757\big] \approx 0.4911$.
- Gradient w.r.t. $\Delta$: $\frac{\partial \mathcal{L}_{\text{PM}}}{\partial \Delta} = \hat{p}_\phi - p = 0.6900 - 0.85 = -0.1600$, pushing $r_\phi(x, y_A)$ up and $r_\phi(x, y_B)$ down until $\hat{p}_\phi = 0.85$.

## 3. RL-CAI Policy Objective

$$\max_\theta\; \mathbb{E}_{x \sim \mathcal{D},\, y \sim \pi_\theta(\cdot \mid x)}\!\Big[r_\phi(x, y) - \beta \, D_{\text{KL}}\big(\pi_\theta(\cdot \mid x) \,\|\, \pi_{\text{SL-CAI}}(\cdot \mid x)\big)\Big]$$
