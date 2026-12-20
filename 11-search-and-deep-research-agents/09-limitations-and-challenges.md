# 09 — Limitations & Challenges

1. **Synthetic Input Quality (AlphaCode):** If generated synthetic inputs miss edge cases (e.g., integer overflow, empty graphs), buggy programs collapse into the same behavioral cluster as correct ones.
2. **Search Latency & Cost (Search-o1):** Sequential multi-hop searches add network latency and extra RiD token overhead; parallelizing independent sub-queries is essential in production.
3. **Conflicting or Stale Web Sources:** Search-o1 must reconcile contradictory documents and temporal staleness rather than blindly trusting the top search snippet.
