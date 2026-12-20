# 03 — Mathematical Foundations

## 1. GRPO Group-Relative Advantage & Objective [18]

Given prompt $q$ and a group of $G$ rollouts $\{o_1, \dots, o_G\} \sim \pi_{	heta_{\text{old}}}(\cdot \mid q)$ with scalar rewards $\{r_1, \dots, r_G\}$:

$$\hat{A}_{i, t} = \frac{r_i - \text{mean}(\{r_1, \dots, r_G\})}{\text{std}(\{r_1, \dots, r_G\}) + \delta}$$

Let $r_{i, t}(\theta) = \frac{\pi_\theta(o_{i,t} \mid q, o_{i,<t})}{\pi_{	heta_{\text{old}}}(o_{i,t} \mid q, o_{i,<t})}$. The GRPO objective is:

$$\mathcal{J}_{\text{GRPO}}(\theta) = \mathbb{E}\!\left[\frac{1}{G}\sum_{i=1}^{G} \frac{1}{|o_i|}\sum_{t=1}^{|o_i|} \min\!\Big(r_{i,t}(\theta)\hat{A}_{i,t},\; \text{clip}\big(r_{i,t}(\theta), 1-\epsilon, 1+\epsilon\big)\hat{A}_{i,t}\Big) - \beta\, \hat{D}_{\text{KL}}(\pi_\theta \,\|\, \pi_{\text{ref}})
ight]$$

### Numerical Example: GRPO Advantages
Suppose $G = 4$ rollouts receive binary rewards $r = [1, 0, 1, 0]$:
- $\mu = 0.5$, $\sigma = 0.5$.
- Advantages: $\hat{A} = [+1.0, -1.0, +1.0, -1.0]$.
Now suppose $r = [1, 1, 1, 1]$ (an easy prompt): $\mu = 1.0, \sigma = 0.0 \implies \hat{A} = [0, 0, 0, 0]$ (zero gradient — motivating DAPO Dynamic Sampling!).

## 2. DAPO Objective [19]

$$\mathcal{J}_{\text{DAPO}}(\theta) = \mathbb{E}\!\left[\frac{1}{\sum_{i=1}^{G} |o_i|} \sum_{i=1}^{G} \sum_{t=1}^{|o_i|} \min\!\Big(r_{i,t}(\theta)\hat{A}_{i,t},\; \text{clip}\big(r_{i,t}(\theta), 1-\epsilon_{\text{low}}, 1+\epsilon_{\text{high}}\big)\hat{A}_{i,t}\Big)
ight]$$
$$\text{subject to}\quad 0 < \Big|\{o_i \mid \text{is\_equivalent}(a, o_i)\}\Big| < G$$

### Numerical Example: Why Clip-Higher Unlocks Exploration [19]
With $\pi_{\text{old}} = 0.01$ and $\hat{A} > 0$:
- Standard $\epsilon = 0.20$: max unclipped $\pi_{\text{new}} = 1.20 \times 0.01 = 0.0120$.
- DAPO $\epsilon_{\text{high}} = 0.28$: max unclipped $\pi_{\text{new}} = 1.28 \times 0.01 = 0.0128$ (+40% larger probability step per update on exploratory tokens!).
