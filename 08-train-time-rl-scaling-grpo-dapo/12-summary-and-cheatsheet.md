# 12 — Summary & Cheatsheet (Module 08)

- **GRPO Advantage [18]:** $\hat{A}_i = \frac{r_i - \mu_G}{\sigma_G + \delta}$ (no critic network!).
- **Unbiased Non-Negative KL [18]:** $\hat{D}_{\text{KL}} = 
ho - \log
ho - 1 \ge 0$, $
ho = \pi_{\text{ref}}/\pi_\theta$.
- **DAPO Four Pillars [19]:** Clip-Higher ($\epsilon_{\text{low}}, \epsilon_{\text{high}}$) + Dynamic Sampling ($0 < \text{correct} < G$) + Token-Level Loss ($\frac{1}{\sum |o_i|}$) + Overlong Reward Shaping.

Next: [Module 09: Open-Ended Evolution & ADAS](../09-open-ended-evolution-and-adas/README.md).
