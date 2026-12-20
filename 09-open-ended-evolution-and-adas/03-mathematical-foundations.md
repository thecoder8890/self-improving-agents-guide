# 03 — Mathematical Foundations

## 1. Bi-Level Optimization Over Agent Program Space
Let $\mathcal{P}$ denote the space of valid Python agent programs $a \in \mathcal{P}$ that invoke a frozen base model $\pi_{\text{base}}$, and let $\mathcal{D}_{\text{val}} = \{(x_i, y_i^*)\}_{i=1}^N$ be a validation benchmark with verifier $V(\hat{y}, y^*) \in [0, 1]$. ADAS solves:

$$a^* = \arg\max_{a \in \mathcal{P}} \mathbb{E}_{(x, y^*) \sim \mathcal{D}_{\text{val}}} \Big[ V\big(a(x; \pi_{\text{base}}),\, y^*\big) \Big] - \lambda \cdot C(a)$$

- **Variables:** $a \in \mathcal{P}$ is an executable agent program; $V(\cdot)$ is task accuracy; $C(a)$ is an optional compute/latency cost penalty; $\lambda \ge 0$ balances accuracy vs. cost.
- **Intuition:** Instead of gradient descent over weights $\theta$, we search over discrete programs $a$ using a Meta Agent proposal distribution $q_{\text{meta}}(a_t \mid \mathcal{A}_{t-1})$.
- **Assumptions:** Base model $\pi_{\text{base}}$ is fixed during search; $V$ is cheap and reliable enough to evaluate dozens of candidate programs.

## 2. MAP-Elites Quality-Diversity Objective
Partition the space of agent behaviors into $K$ discrete niches via a behavioral descriptor function $b: \mathcal{P} \to \{1, \dots, K\}$ (for example, $b(a) = (\text{call\_budget\_bin}, \text{has\_verifier\_loop})$). MAP-Elites maximizes the **QD-Score**:

$$\text{QD}(\mathcal{A}) = \sum_{k=1}^{K} \max_{a \in \mathcal{A} :\, b(a) = k} F(a)$$

- **Variables:** $b(a)$ maps a program to a behavioral cell $k$; $F(a)$ is its empirical fitness; empty cells contribute $0$.
- **Step-by-Step Numerical Example:** Suppose we have 3 niches: Single-Call ($k=1$), Parallel-Vote ($k=2$), and Iterative-Refine ($k=3$).
  - Iteration 1: Single-Call baseline achieves $F = 0.60 \implies \text{QD} = 0.60$.
  - Iteration 2: Parallel-Vote candidate achieves $F = 0.72 \implies \text{QD} = 0.60 + 0.72 = 1.32$.
  - Iteration 3: Iterative-Refine candidate achieves $F = 0.68$. Even though $0.68 < 0.72$, it fills niche $k=3$, lifting $\text{QD} = 0.60 + 0.72 + 0.68 = 2.00$ and preserving a stepping stone that can be hybridized with Parallel-Vote on Iteration 4.

## 3. Standard Error for Reliable Archive Ranking
With $N$ binary validation tasks and empirical accuracy $\hat{p}$, the 95% confidence half-width is:

$$\text{ME}_{95} = 1.96 \sqrt{\frac{\hat{p}(1 - \hat{p})}{N}}$$

For $N = 100$ tasks and $\hat{p} = 0.70$, $\text{ME}_{95} = 1.96 \sqrt{0.21 / 100} \approx 0.090$ (9 percentage points). Comparing candidates on tiny validation sets ($N < 50$) causes selection noise and overfitting to evaluation quirks.
