# 09 — Limitations & Open Challenges

1. **Exponential Error Compounding:** Even a 95% reliable per-step policy drops to $0.95^{30} \approx 21.5\%$ over a 30-step unverified horizon. Long-horizon autonomy demands strong intermediate verification and backtracking.
2. **Verification Bottleneck in Open-Ended Domains:** Code and math have crisp verifiers, whereas legal drafting, medical triage, and open-ended research lack cheap, infallible oracles—creating vulnerability to **reward hacking** when optimizing imperfect proxy judges.
3. **Irreversible Actions & Security:** Unlike simulated math benchmarks, real tool calls (sending emails, executing trades, mutating databases) cannot be undone. Prompt injection in untrusted observations can hijack tool invocations unless authorization and sandboxing are enforced outside the LLM.
4. **Latency & Cost Explosion:** Multi-step loops and repeated sampling multiply token consumption and wall-clock latency by $5\times$–$100\times$, requiring adaptive compute controllers (Snell et al. [3]).
5. **Evaluation Fragility:** Static benchmarks saturate quickly and suffer from data contamination, motivating live, long-horizon, and economic evaluations (METR [32], GDPval [33], DeepScholar-Bench [34]).
