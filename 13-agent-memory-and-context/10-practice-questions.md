# 10 — Practice Questions

1. Distinguish **episodic**, **semantic**, and **procedural** memory in an autonomous coding agent. Give a concrete example of each.
2. In MemGPT [30], why does the agent need a `request_heartbeat` flag when calling `archival_memory_search`?
3. Calculate the FP16 KV-cache size (in GB) for a 64-layer model with $H_{\text{kv}} = 8$, $d_h = 128$, and $N = 100{,}000$ tokens. How much memory is saved if a Cartridge compresses it to $M = 2{,}000$ tokens?
4. Why does naive KV-cache concatenation fail for multi-chunk RAG, and how does CacheBlend's HKVD heuristic [31] fix it?
5. When is **Cartridges** [29] preferable to **CacheBlend** [31], and vice versa?
