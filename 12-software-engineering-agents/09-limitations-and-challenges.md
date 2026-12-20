# 09 — Limitations & Challenges

1. **Repository-Scale Context Limits:** Large monorepos exceed context windows; missing a single downstream caller causes subtle regressions.
2. **Flaky & Non-Deterministic Tests:** Network calls, timestamps, or concurrency races corrupt the patch-test cross-evaluation matrix.
3. **Hardware Portability (KernelBench):** A kernel optimized for an NVIDIA H100 may regress on an A100 or L4 due to shared-memory and warp-occupancy differences.
