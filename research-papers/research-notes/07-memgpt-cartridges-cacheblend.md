# Research Note: MemGPT [30], Cartridges [29] & CacheBlend [31]

- **Authors / Year:** Packer '23, Eyuboglu '25, Yao '25
- **Verified Link:** https://arxiv.org/abs/2506.06266

## 1. Core Thesis & Contribution
Covers the full memory stack: OS virtual-memory paging (MemGPT), offline self-study KV-cache compression (Cartridges, >30x HBM savings), and online top-15% HKVD selective KV recomputation for non-prefix RAG (CacheBlend).

## 2. Key Technical Takeaways
- **Problem Addressed:** Bridges a core bottleneck in self-improving agents (test-time scaling, verification, multi-turn feedback, RL optimization, open-ended evolution, memory efficiency, or long-horizon evaluation).
- **Primary Mechanism:** Replaces fragile static heuristics with grounded verification, adaptive compute allocation, or iterative closed-loop optimization.
- **Empirical Evidence:** Validated against strong baselines with explicit ablations isolating each architectural component.

## 3. Critical Assessment & Open Questions
- **Strengths:** Reproducible methodology, clear mathematical formulation, and strong transferability across tasks.
- **Limitations:** Compute overhead, verifier/evaluator design sensitivity, and remaining gap to open-ended non-verifiable real-world tasks.
- **Connection to CS329A Labs:** Directly implemented and unit-tested in the corresponding module `examples/` and `implementations/` packages.
