# 06 — Research Paper Analysis

## 1. MemGPT (Packer et al., 2023) [30]
- **Link:** `https://arxiv.org/abs/2310.08560`
- **Insight:** Virtual memory paging (classic OS design) maps cleanly onto LLM context management, enabling unbounded conversational memory and multi-document analysis beyond fixed context limits.

## 2. Cartridges (Eyuboglu et al., 2025) [29]
- **Link:** `https://arxiv.org/abs/2506.06266`
- **Insight:** Shifts corpus reading from **online prefill** to **offline self-study distillation** into a tiny KV-cache Cartridge, achieving $>30\times$ KV memory compression and dramatic serving throughput gains for repeatedly queried repositories, legal corpora, or codebases.

## 3. CacheBlend (Yao et al., EuroSys 2025) [31]
- **Link:** `https://arxiv.org/abs/2405.16444`
- **Insight:** Solves the non-prefix KV reuse problem in RAG by proving cross-chunk attention deviation is highly sparse (~15% HKVD tokens), enabling pipelined KV loading + selective recomputation with $2.2\times$–$3.3\times$ TTFT speedups.
