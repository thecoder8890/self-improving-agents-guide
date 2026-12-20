# 04 — Algorithms

## Algorithm 1: MemGPT Paging & Heartbeat Loop [30]
```text
Input: User message u, MainContext (working_mem + fifo_queue), ArchivalStore, max_steps S
1. Append u to fifo_queue
2. If token_count(MainContext) > 0.70 * MAX_CTX:
     Evict oldest half of fifo_queue -> summarize -> insert into RecallStore
     Inject system warning: "Memory pressure: save critical facts to working_mem"
3. For step = 1 to S:
     action <- LLM(MainContext)
     If action is memory_tool (search/insert/replace):
         obs <- ExecuteMemoryTool(action)
         Append obs to MainContext
         If action.request_heartbeat: continue
     Else:
         return action.user_reply
```

## Algorithm 2: CacheBlend Selective KV Recomputation [31]
```text
Input: Retrieved chunks [c_1, ..., c_m], pre-computed KV caches, recompute_ratio r
1. Load pre-computed KV caches for c_1..c_m (pipelined with GPU compute)
2. At Layer 1: compute true cross-chunk V_full for all tokens and measure delta_i = ||V_full - V_iso||_2
3. Select HKVD index set I_recomp = TopRPercent(delta, r)
4. For layer l = 2 to L:
     Recompute Q, K, V only for tokens i in I_recomp; reuse cached K, V for all other tokens
     Run attention with fused KV cache
5. Decode answer tokens from fused KV cache
```
