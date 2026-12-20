# Homework 3 — Reference Solutions

## Problem 1
$\mathbb{E}[C] = 0.2 + 0.20 \times 40 = 8.2\text{ s}$ vs. $40\text{ s}$ without cascade $\implies 4.88\times$ speedup.

## Problem 2
Per token: $2 \times 40 \times 8 \times 128 \times 2 = 163{,}840\text{ bytes} = 160\text{ KB/token}$.
- 200,000 tokens $\approx 30.52\text{ GB}$.
- 4,096-token Cartridge $\approx 0.625\text{ GB}$ ($48.8\times$ reduction).
- Choose **CacheBlend** when the underlying documents change frequently and dynamic per-query subsets are retrieved; choose **Cartridges** when a large static corpus is queried heavily.

## Problem 3
Without recovery: $0.97^{30} = 40.1\%$ survival. Production gate: require self-verification + retry loops until `pass^5 >= 0.95` on golden scenarios, enforce hard USD budget and RBAC scopes, and route high-impact financial mutations to HITL approval.
