# 03 — Mathematical Foundations

## 1. ORM vs. PRM Training Objectives [6][7][8]

For problem $p$ and solution $s = (s_1, \dots, s_K)$:

**Outcome Reward Model (ORM):**
$$\mathcal{L}_{\text{ORM}}(\phi) = -\Big[y_s \log r_\phi(p, s) + (1 - y_s)\log\big(1 - r_\phi(p, s)\big)\Big]$$

**Process Reward Model (PRM):**
$$\mathcal{L}_{\text{PRM}}(\phi) = -\sum_{i=1}^{K} \Big[y_{s_i} \log r_\phi(p, s_{\le i}) + (1 - y_{s_i})\log\big(1 - r_\phi(p, s_{\le i})\big)\Big]$$

- **Trajectory Score Aggregation at Test Time:**
  $$S_{\text{prod}}(s) = \prod_{i=1}^{K} r_\phi(p, s_{\le i}), \qquad S_{\text{min}}(s) = \min_{1 \le i \le K} r_\phi(p, s_{\le i})$$

### Numerical Example: Why PRM Catches Flawed Reasoning
Compare two 3-step solutions:
- Solution A has step probabilities $[0.95, 0.90, 0.92] \implies S_{\text{prod}} = 0.7866,\; S_{\text{min}} = 0.90$.
- Solution B has an algebra error in step 2: $[0.98, 0.15, 0.95] \implies S_{\text{prod}} = 0.1397,\; S_{\text{min}} = 0.15$.
Even though Solution B has a high average ($0.693$), both product and min aggregation immediately reject it!

## 2. Math-Shepherd Monte Carlo Step Estimators [8]

Given $N$ independent rollouts from prefix $s_{\le i}$ yielding final answers $\{a_1, \dots, a_N\}$ and ground-truth answer $a^*$:

$$y_{s_i}^{\text{HE}} = \begin{cases} 1 & \text{if } \exists j \in \{1,\dots,N\} \text{ s.t. } a_j = a^* \\ 0 & \text{otherwise} \end{cases}, \qquad y_{s_i}^{\text{SE}} = \frac{1}{N} \sum_{j=1}^{N} \mathbb{I}(a_j = a^*)$$

- **Intuition:** $y_{s_i}^{\text{SE}}$ is an unbiased Monte Carlo estimate of the **value function** $V^{\pi}(p, s_{\le i})$ under the completer policy $\pi$.

## 3. Log-Odds Aggregation of Independent Weak Verifiers (Weaver Intuition) [5]

Suppose $M$ binary verifiers $v_1, \dots, v_M \in \{0, 1\}$ are conditionally independent given true correctness $Y \in \{0, 1\}$, with known accuracies $\alpha_m = P(v_m = Y) > 0.5$. By Bayes' theorem, the posterior log-odds of $Y = 1$ given verifier votes $\mathbf{v}$ are:

$$\log \frac{P(Y = 1 \mid \mathbf{v})}{P(Y = 0 \mid \mathbf{v})} = \log \frac{P(Y = 1)}{P(Y = 0)} + \sum_{m=1}^{M} (2 v_m - 1) \log \frac{\alpha_m}{1 - \alpha_m}$$

### Numerical Example
Suppose prior $P(Y=1) = 0.5$ ($\log\text{-odds}=0$) and 3 weak verifiers have accuracies $\alpha = [0.75, 0.70, 0.60]$:
- Weights $w_m = \ln(\alpha_m / (1 - \alpha_m)) = [1.099, 0.847, 0.405]$.
- If verifiers 1 & 2 say **Correct** ($+1$) and verifier 3 says **Incorrect** ($-1$):
  $$\text{log-odds} = 1.099 + 0.847 - 0.405 = 1.541 \implies P(Y=1 \mid \mathbf{v}) = \sigma(1.541) \approx 0.824$$
Combining three modest verifiers yields **82.4%** confidence—strictly stronger than any single verifier!
