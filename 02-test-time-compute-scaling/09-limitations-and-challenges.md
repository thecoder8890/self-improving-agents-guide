# 09 — Limitations & Open Challenges

1. **The Verification Plateau:** Without an external oracle (compiler, proof assistant), majority voting and learned reward models plateau past ~100–256 samples [1]. Repeatedly sampling a systematically biased model simply amplifies the most common *wrong* answer.
2. **Zero-Support Failure ($p_i = 0$):** Repeated sampling can only amplify non-zero probability mass. If a smaller model lacks fundamental domain knowledge ($p_i \approx 0$), no practical $N$ rescues it—pre-training or retrieval is required [3].
3. **Difficulty-Estimation Overhead:** Compute-optimal routing assumes you can accurately predict prompt difficulty cheaply before committing compute. Misrouting hard problems to small budgets loses accuracy; misrouting easy problems wastes FLOPs.
4. **Tail Latency & KV-Cache Pressure:** While parallel Best-of-N hides wall-clock latency via batching, batching $N = 64$ long-context rollouts saturates GPU HBM KV-cache capacity.
