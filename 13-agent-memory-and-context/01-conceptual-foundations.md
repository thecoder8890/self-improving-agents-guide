# 01 — Conceptual Foundations: Agent Memory & Context Engineering

## Beginner-Friendly Introduction
A vanilla LLM is stateless: every request starts fresh, and its active context window behaves like limited RAM. For long-horizon agents that work across days, codebases, or customer accounts, **memory** is the second axis of self-improvement (alongside inference scaling and weight training).

## Four Types of Agent Memory
1. **Working / Short-Term Memory:** The active prompt and KV cache inside the current context window—fast, high-bandwidth, but bounded and expensive ($O(L^2)$ prefill / $O(L)$ KV memory).
2. **Episodic Memory:** Timestamped logs of past agent trajectories, user interactions, and failure reflections (what happened and when).
3. **Semantic Memory:** Structured facts, entities, and vector-indexed knowledge graphs extracted from documents or conversations.
4. **Procedural Memory:** Reusable skills, playbooks, tool wrappers, and learned heuristics ("how to do X reliably").

## Three Research Pillars in Lecture 14
- **MemGPT [30]:** Virtualizes context like an OS—giving the LLM explicit system calls to page data between RAM (main context) and disk (archival/recall stores).
- **Cartridges [29]:** Compresses a massive corpus (e.g., an entire repo or textbook) into a compact, trained **KV-cache Cartridge** via offline synthetic self-study, shrinking serving memory by $>30\times$ while preserving QA quality.
- **CacheBlend [31]:** Accelerates RAG serving by reusing pre-computed KV caches across dynamically retrieved chunks and selectively recomputing only the small fraction of tokens whose cross-chunk attention shifts most.
