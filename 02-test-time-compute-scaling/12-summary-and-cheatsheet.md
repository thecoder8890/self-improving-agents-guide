# 12 — Summary & Cheatsheet (Module 02)

## Key Formulae
- **Unbiased `pass@k`:** $\widehat{\text{pass}@k} = 1 - \prod_{j=0}^{k-1} \frac{n - c - j}{n - j}$
- **Power-Law Failure Decay:** $\mathbb{E}_{p \sim \text{Beta}(\alpha,\beta)}[(1-p)^k] \sim C \cdot k^{-\alpha}$
- **Dense Transformer Inference FLOPs/token:** $\approx 2(P + 2 L d_{\text{model}} S)$

## Decision Rules
- **Easy prompt:** Greedy or 2-step sequential revision.
- **Medium prompt:** Weighted Best-of-N ($N = 4\text{–}16$).
- **Hard prompt (verifiable):** Wide repeated sampling + deterministic verifier or PRM beam search.
- **Always** pair repeated sampling with $\tau > 0$ (typically $0.6\text{–}0.9$) to preserve trajectory diversity.

## Next Module
Continue to [Module 03: Verification & Reward Models](../03-verification-and-reward-models/README.md).
