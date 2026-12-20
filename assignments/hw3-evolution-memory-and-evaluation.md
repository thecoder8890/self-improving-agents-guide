# Homework 3: Open-Ended Evolution, Memory Systems & Long-Horizon Evaluation

**Aligned Modules:** Modules 09–16 | **Estimated Time:** 8–10 hours

## Problem 1: Evaluation Cascade Speedup & MAP-Elites (30 pts)
An AlphaEvolve-style [22] kernel optimizer uses a 2-stage cascade: Stage 1 (syntax + 2 small unit tests, 0.2s, 80% rejection rate) and Stage 2 (full GPU profiler, 40s). Compute the expected cost per candidate and speedup factor.

## Problem 2: KV-Cache Compression & CacheBlend Math (35 pts)
For a 40-layer GQA model ($H_{\text{kv}} = 8, d_h = 128$, BF16), compute the KV cache memory for a 200,000-token compliance corpus vs. a 4,096-token **Cartridge** [29]. Explain when you would choose **CacheBlend** [31] instead of Cartridges.

## Problem 3: Long-Horizon Evaluation & Production Guardrails (35 pts)
Given a financial reconciliation agent with per-step reliability $97\%$ over 30 steps, compute end-to-end trajectory survival without recovery. Then design a **METR $H_{50}/H_{80}$** + `pass^5` + HITL deployment gate using `implementations/evaluation-framework/evaluator.py`.
