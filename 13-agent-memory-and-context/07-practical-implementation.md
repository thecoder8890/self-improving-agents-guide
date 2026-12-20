# 07 — Practical Implementation

See [`examples/memory_context_lab.py`](./examples/memory_context_lab.py) and [`tests/test_memory_context_lab.py`](./tests/test_memory_context_lab.py).

## What the Lab Implements
1. **MemGPT-Style Paging Manager:** Manages a bounded FIFO working window, triggers automatic eviction to Recall Storage when token pressure exceeds 70%, and supports keyword archival retrieval.
2. **KV-Cache & CacheBlend Simulator:** Computes exact KV-cache memory footprints (Raw vs. Cartridge) and selects the top-$r\%$ HKVD tokens for selective recomputation.

```bash
python3 13-agent-memory-and-context/examples/memory_context_lab.py
python3 -m unittest discover -s 13-agent-memory-and-context/tests -v
```
