# 01 — ML & RL Theory Interview Round

## High-Frequency Questions & Rubric-Ready Answers
1. **Why did DeepSeekMath/R1 replace PPO with GRPO, and what did DAPO fix?**
   - *Core points:* PPO requires a policy-sized Critic $V_\psi$ (massive VRAM overhead + noisy token-level value estimates under sparse outcome rewards). GRPO samples $G$ rollouts per prompt and normalizes rewards within the group ($\hat{A}_i = (r_i - \mu_G)/\sigma_G$). DAPO fixes four failure modes at scale: **Clip-Higher** (prevents entropy collapse), **Dynamic Sampling** (drops zero-variance all-0/all-1 groups), **Token-Level Loss** (removes length bias), and **Overlong Reward Shaping** (smooths truncation noise).
2. **When does scaling test-time compute beat scaling model size?**
   - *Core points:* Snell et al. [3] show smaller models with compute-optimal test-time search (revision on easy prompts, PRM tree search on hard prompts) outperform $14\times$ larger models on FLOP-matched verifiable reasoning—*provided* a reliable verifier exists and base coverage `pass@k` is non-zero.
3. **Why is STaR mathematically weaker than GRPO?**
   - *Core points:* STaR (filtered SFT) only reinforces winning traces (equivalent to REINFORCE with baseline $b=0$); it applies zero negative gradient to frequent failure modes. GRPO explicitly pushes down below-average rollouts ($\hat{A}_i < 0$).
4. **How do Cartridges [29] and CacheBlend [31] solve different KV-cache bottlenecks?**
   - *Core points:* Cartridges compresses a large *static* corpus offline into a tiny virtual KV cache ($>30\times$ HBM reduction); CacheBlend accelerates *dynamic* non-prefix RAG online by recomputing only the top-~15% HKVD tokens ($2\times$–$3\times$ TTFT speedup).
