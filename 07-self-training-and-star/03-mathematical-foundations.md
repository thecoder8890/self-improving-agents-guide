# 03 — Mathematical Foundations

## 1. STaR as Reward-Filtered Policy Gradient [17]

Given dataset $\mathcal{D} = \{(x_i, y_i^*)\}_{i=1}^M$, let $r_i$ be a generated rationale and $\hat{y}_i$ the extracted answer, with binary reward $R(\hat{y}_i, y_i^*) = \mathbb{I}(\hat{y}_i = y_i^*)$. The exact RL objective is:

$$J(\theta) = \sum_{i=1}^{M} \mathbb{E}_{(r_i, \hat{y}_i) \sim \pi_\theta(\cdot \mid x_i)}\!\big[\mathbb{I}(\hat{y}_i = y_i^*)\big]$$

Its policy gradient is:

$$
abla_\theta J(\theta) = \sum_{i=1}^{M} \mathbb{E}_{(r_i, \hat{y}_i) \sim \pi_\theta}\!\Big[\mathbb{I}(\hat{y}_i = y_i^*)\, 
abla_\theta \log \pi_\theta(r_i, \hat{y}_i \mid x_i)\Big]$$

**Key Insight:** When sampling trajectories from the current policy and discarding all samples with $\mathbb{I}(\hat{y}_i = y_i^*) = 0$, standard cross-entropy SFT on the surviving samples is mathematically identical to a **binary-reward REINFORCE update with baseline $b = 0$**!

### Numerical Example: Iterative Bootstrapping Gain
Suppose a benchmark has 100 problems. At Iteration 1, model $M_0$ solves 25 directly; rationalization recovers valid traces for 30 of the 75 failures $\implies$ 55 training traces (vs. 25 without rationalization). After fine-tuning $M_0 \to M_1$, direct solve rate rises to 48%, and Iteration 2 rationalization recovers 26 more $\implies$ 74 training traces.
