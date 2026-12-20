# 12 — Summary & Cheatsheet

- **Memory Taxonomy:** Working (in-context), Episodic (events), Semantic (facts), Procedural (skills).
- **MemGPT [30]:** OS virtual-memory paging (`working_mem` + FIFO queue $\leftrightarrow$ Recall/Archival disk) with pressure interrupts & heartbeats.
- **Cartridges [29]:** Offline self-study KL distillation compresses $N$-token corpus KV cache into $M \ll N$ virtual tokens ($>30\times$ HBM savings).
- **CacheBlend [31]:** Recompute top-~15% HKVD tokens across layers to fuse non-prefix RAG KV caches ($2.2\times$–$3.3\times$ TTFT speedup).
