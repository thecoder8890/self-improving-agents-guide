# 03 — Mathematical Foundations

## 1. Unbiased `pass@k` Coverage Estimator

For a problem $i$, suppose we draw $n$ independent samples at temperature $\tau > 0$ and $c_i \in \{0, \dots, n\}$ pass the verifier. The exact probability that a random subset of size $k \le n$ contains at least one correct solution is [S7][1]:

$$\widehat{\text{pass}@k}_i = 1 - \frac{\binom{n - c_i}{k}}{\binom{n}{k}} = 1 - \prod_{j=0}^{k-1} \frac{n - c_i - j}{n - j}$$

- **Assumptions:** Samples are i.i.d. draws from $\pi_\theta(\cdot \mid x)$; if $n - c_i < k$, then $\widehat{\text{pass}@k}_i = 1$.
- **Numerical Example:** Let $n = 20$ samples, $c = 2$ correct, and evaluate $k = 5$:
  $$\prod_{j=0}^{4} \frac{18 - j}{20 - j} = \frac{18 \cdot 17 \cdot 16 \cdot 15 \cdot 14}{20 \cdot 19 \cdot 18 \cdot 17 \cdot 16} = \frac{15 \cdot 14}{20 \cdot 19} = \frac{210}{380} \approx 0.5526$$
  $$\widehat{\text{pass}@5} = 1 - 0.5526 = 0.4474 \quad (44.74\%)$$
  *(Compare with naive $1 - (1 - 2/20)^5 = 0.4095$, which underestimates true `pass@5` by nearly 3.8 points!)*

## 2. How Heterogeneous Difficulties Produce Power-Law Scaling [4]

Suppose problem success probabilities $p \in (0, 1)$ across a benchmark follow a Beta distribution $p \sim \text{Beta}(\alpha, \beta)$ with density $f(p) \propto p^{\alpha - 1}(1-p)^{\beta - 1}$. The expected failure rate after $k$ i.i.d. samples is:

$$\mathbb{E}_{p}[\text{fail}@k] = \int_0^1 (1 - p)^k f(p)\,dp = \frac{B(\alpha, \beta + k)}{B(\alpha, \beta)} \sim \frac{\Gamma(\alpha + \beta)}{\Gamma(\beta)}\, k^{-\alpha} \quad \text{as } k \to \infty$$

- **Intuition:** The exponent $\alpha$ is governed by the density of **hard problems near $p \to 0$**. A smaller $\alpha$ means a heavier tail of hard problems and slower power-law decay.

## 3. Compute-Optimal Test-Time Allocation [3]

Let $\text{Target}(\theta, N, q)$ be the output distribution induced by test-time hyperparameters $\theta$ (e.g., ratio of parallel width to sequential depth) under compute budget $N$ on prompt $q$ with ground truth $y^*(q)$:

$$\theta^*_{q, y^*(q)}(N) = \arg\max_{\theta}\; \mathbb{E}_{y \sim \text{Target}(\theta, N, q)}\!\Big[\mathbb{I}\big(y = y^*(q)\big)\Big]$$

In practice, Snell et al. [3] approximate prompt difficulty into discrete bins (using a lightweight difficulty estimator) and select the pre-calibrated strategy $\theta^*(\text{bin}, N)$ that maximizes validation accuracy for that bin and budget.

## 4. Inference FLOPs Approximation [1]

For a dense Transformer with $P$ parameters, $L$ layers, hidden dimension $d_{\text{model}}$, and sequence context length $S$, approximate FLOPs per generated token are:

$$\text{FLOPs}_{\text{tok}}(S) \approx 2\big(P + 2 L d_{\text{model}} S\big)$$

Total inference FLOPs for $N$ samples with prompt length $S_{\text{in}}$ and average output length $S_{\text{out}}$ scale linearly with $N$ when the prompt KV cache is shared across samples:

$$\text{FLOPs}_{\text{total}}(N) \approx \text{FLOPs}_{\text{prefill}}(S_{\text{in}}) + N \cdot S_{\text{out}} \cdot \text{FLOPs}_{\text{tok}}\!\left(S_{\text{in}} + \frac{S_{\text{out}}}{2}\right)$$
