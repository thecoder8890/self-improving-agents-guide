# Homework 1 — Reference Solutions

## Problem 1
1. $1 - (1 - c/n)^k$ samples *with* replacement, ignoring that drawing a failed sample depletes the pool of remaining failures; the unbiased hypergeometric estimator is $1 - \binom{n-c}{k}/\binom{n}{k}$.
2. For $n=20, c=2$: `pass@1 = 0.10`, `pass@4 = 1 - C(18,4)/C(20,4) = 1 - 3060/4845 = 0.3684`, `pass@8 = 1 - C(12,8)/C(20,8)`? Careful: $\binom{18}{8}/\binom{20}{8} = \frac{12 \times 11}{20 \times 19} = \frac{132}{380} = 0.3474 \implies \text{pass@8} = 0.6526$.
3. Generation-Verification Gap = Coverage (`0.85`) $-$ Verified Selection (`0.55`) = **30 percentage points** of untapped model capability.

## Problem 2
- `min` = `0.20`; `prod` = $0.95^9 \times 0.20 \approx 0.6302 \times 0.20 = 0.1260$. Both strongly penalize the single flawed step, whereas an ORM looking only at the final answer might miss a lucky wrong derivation.
- Math-Shepherd runs $K$ rollouts per intermediate step to estimate its probability of reaching the correct final answer; trade-off is $O(T \cdot K)$ inference compute per training problem.

## Problem 3
Weight each weak verifier $m$ proportionally to its log-odds $\ln\frac{p_m}{1 - p_m}$: noisy verifiers ($p=0.55$) get weight $\approx 0.20$, while the strong verifier ($p=0.90$) gets weight $\approx 2.20$, ensuring the strong verifier overrides correlated noise.
