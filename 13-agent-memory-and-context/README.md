# Module 13: Augmenting Agents with Memory & Context Engineering

**Official CS329A Mapping:** Lecture 14 — *Augmenting Agents with Memory* (Fri Nov 7, 2025; Guest: Junchen Jiang, LMCache / UChicago)
**Required Readings:**
- [29] Eyuboglu et al. (2025) — *Cartridges: Lightweight and general-purpose long context representations via self-study* (`https://arxiv.org/abs/2506.06266`)
- [30] Packer et al. (2023) — *MemGPT: Towards LLMs as Operating Systems* (`https://arxiv.org/abs/2310.08560`)
- [31] Yao et al. (EuroSys 2025) — *CacheBlend: Fast Large Language Model Serving for RAG with Cached Knowledge Fusion* (`https://arxiv.org/abs/2405.16444`)
**Prerequisites:** [Module 04](../04-tool-use-react-and-rlef/README.md), [Module 06](../06-multi-step-reasoning-and-planning/README.md)

## Learning Objectives
1. Categorize agent memory architectures: **working (in-context)**, **episodic**, **semantic**, and **procedural** memory.
2. Explain **MemGPT** [30]: treating the LLM context window like OS virtual memory with explicit paging tools (`core_memory_replace`, `archival_memory_search`, `recall_memory_search`).
3. Analyze **Cartridges** [29]: compressing huge static corpora into tiny, reusable KV-cache representations via offline **self-study** distillation.
4. Derive **CacheBlend** [31]: why naively concatenating pre-computed KV caches breaks cross-chunk attention, and how selective token recomputation (top-15% HKVD tokens) recovers quality at $2\times$–$3\times$ lower TTFT.
5. Implement an offline hierarchical memory + KV-cache selective recomputation lab (`examples/memory_context_lab.py`).

## Module Map
- [01-conceptual-foundations.md](./01-conceptual-foundations.md)
- [02-detailed-explanation.md](./02-detailed-explanation.md)
- [03-mathematical-foundations.md](./03-mathematical-foundations.md)
- [04-algorithms.md](./04-algorithms.md)
- [05-architecture-and-diagrams.md](./05-architecture-and-diagrams.md)
- [06-research-paper-analysis.md](./06-research-paper-analysis.md)
- [07-practical-implementation.md](./07-practical-implementation.md)
- [08-real-world-applications.md](./08-real-world-applications.md)
- [09-limitations-and-challenges.md](./09-limitations-and-challenges.md)
- [10-practice-questions.md](./10-practice-questions.md)
- [11-interview-questions.md](./11-interview-questions.md)
- [12-summary-and-cheatsheet.md](./12-summary-and-cheatsheet.md)
- [references.md](./references.md)
