# 03 — Mathematical Foundations

## 1. METR Logistic Time-Horizon Model [32]
Model the probability that an agent succeeds on a task requiring human duration $t$ (in minutes) as:

$$P(\text{success} \mid t) = \sigma\!\big(\beta_0 + \beta_1 \ln t\big) = \frac{1}{1 + \exp\big(-(\beta_0 + \beta_1 \ln t)\big)}, \quad \beta_1 < 0$$

Setting $P = 0.50$ gives $\beta_0 + \beta_1 \ln H_{50} = 0$, hence the **50% time horizon** is:

$$H_{50} = \exp\!\left(-\frac{\beta_0}{\beta_1}\right)$$

And the **80% time horizon** ($P = 0.80 \implies \text{logit}(0.80) = \ln 4 \approx 1.386$) is:

$$H_{80} = \exp\!\left(\frac{\ln 4 - \beta_0}{\beta_1}\right)$$

- **Numerical Example:** Suppose $\beta_0 = 4.0$ and $\beta_1 = -1.0$:
  - $H_{50} = \exp(4.0) \approx 54.6\text{ minutes}$.
  - $H_{80} = \exp(4.0 - 1.386) = \exp(2.614) \approx 13.7\text{ minutes}$ (much shorter for high-reliability autonomy!).

## 2. Compounding Step Error Over Horizon $T$
If an agent executes $T$ sequential tool steps, each independently succeeding with probability $1 - \varepsilon$:

$$P(\text{all } T \text{ steps succeed}) = (1 - \varepsilon)^T \approx e^{-\varepsilon T}$$

Even a 98% per-step reliability ($\varepsilon = 0.02$) drops to $0.98^{50} = 36.4\%$ over a 50-step trajectory unless the agent has **self-verification and error recovery**!

## 3. Cost Per Solved Task (CPST)
$$\text{CPST} = \frac{\text{Total API + Compute Cost Across } N \text{ Tasks}}{\text{Number of Verified Solved Tasks}}$$

A cheaper model with 40% accuracy at \$0.02/run has $\text{CPST} = \$0.05$; a frontier model with 80% accuracy at \$0.20/run has $\text{CPST} = \$0.25$.
