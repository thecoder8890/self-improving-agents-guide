# 02 — Detailed Theoretical Explanation

## 1. MemGPT: LLM as an Operating System [30]
Even with 128K–1M token context windows, stuffing everything into prompt context degrades attention ("lost in the middle") and skyrockets token cost. MemGPT partitions memory into:
- **Main Context (RAM):** System instructions + editable **Working Context** (pinned user/task facts) + FIFO message queue. When the queue reaches a pressure threshold (e.g., 70% full), MemGPT injects a `memory_pressure` interrupt.
- **External Context (Disk):** **Recall Storage** (searchable conversation history) and **Archival Storage** (vector-indexed long-term documents).
- **Control Flow:** The LLM invokes memory functions (`archival_memory_insert`, `archival_memory_search`, `core_memory_append`) and emits a `request_heartbeat=True` flag to chain multiple memory operations before replying to the user.

## 2. Cartridges: Self-Study KV-Cache Compression [29]
Prefix caching only works if you keep the full $N$-token KV cache in GPU HBM—which can consume tens of gigabytes per corpus. **Cartridges** trains a tiny sequence of $M \ll N$ virtual KV tokens (e.g., $M = 2048$ replacing $N = 100{,}000$) for a corpus:
1. **Offline Self-Study:** Generate synthetic QA/reasoning conversations grounded in the corpus.
2. **Context Distillation:** Minimize the KL divergence between the teacher model (conditioned on the full raw corpus) and the student model (conditioned only on the compact Cartridge KV cache).
3. **Zero-Overhead Serving:** At runtime, mount the Cartridge directly into standard Transformer KV-cache slots—yielding up to **$38.6\times$ memory reduction** and **$26\times$ throughput improvement** with negligible accuracy loss [29].

## 3. CacheBlend: Fast KV Fusion for Non-Prefix RAG [31]
Standard prefix caching requires exact prefix matches; in RAG, chunks `[A, B, C]` retrieved in a new order invalidate prefix caches. Naively concatenating individually pre-computed KV caches for `A`, `B`, `C` skips cross-attention between `B` and `A`, hurting answer quality. **CacheBlend** observes that only ~15% of tokens—called **High KV Deviation (HKVD)** tokens—experience large KV shifts when cross-chunk context changes. Recomputing KV states *only* for those top-$r\%$ tokens (pipelined with KV loading from CPU/SSD) recovers full-prefill accuracy while cutting Time-To-First-Token (TTFT) by **$2.2\times$–$3.3\times$** [31].
