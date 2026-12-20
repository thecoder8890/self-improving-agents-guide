# 08 — Real-World Applications

1. **Cold-Start SFT Before RL:** Modern reasoning pipelines (such as DeepSeek-R1-style training) use rejection sampling / STaR-like filtered traces to warm-start SFT before launching online GRPO/DAPO RL.
2. **Domain-Specific Synthetic Data Generation:** Bootstrapping verified SQL, financial underwriting, or code-debugging traces using existing outcome labels without hiring expert annotators.
