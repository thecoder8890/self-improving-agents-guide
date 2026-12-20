# 11 — Interview Questions

### Q1: When should you use RAG, Long-Context, MemGPT paging, Cartridges, or CacheBlend?
**Strong Answer:** Use **CacheBlend + RAG** when dynamic subsets of frequently changing chunks are retrieved per query and TTFT latency matters. Use **Cartridges** when a large, relatively static corpus (e.g., a textbook, compliance manual, or codebase) is queried heavily across many users and HBM memory is the bottleneck. Use **MemGPT** for stateful, multi-session agents that must read/write evolving user and episodic state over weeks.

### Q2: How do you prevent stale or hallucinated facts from poisoning an agent's long-term memory?
**Strong Answer:** Attach metadata (`timestamp`, `source_uri`, `confidence`, `ttl`) to every memory entry; run write-time conflict detection against existing semantic memories; prefer append-only versioned updates over silent overwrites; and separate verified system-tool observations from unverified model inferences.
