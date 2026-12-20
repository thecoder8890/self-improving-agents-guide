from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, List, Tuple


@dataclass
class MemGPTManager:
    max_fifo_items: int = 4
    working_memory: Dict[str, str] = field(default_factory=dict)
    fifo_queue: List[str] = field(default_factory=list)
    recall_store: List[str] = field(default_factory=list)
    archival_store: List[str] = field(default_factory=list)

    def push_message(self, msg: str) -> bool:
        self.fifo_queue.append(msg)
        if len(self.fifo_queue) > self.max_fifo_items:
            evict_n = len(self.fifo_queue) // 2
            self.recall_store.extend(self.fifo_queue[:evict_n])
            self.fifo_queue = self.fifo_queue[evict_n:]
            return True  # memory pressure eviction occurred
        return False

    def archival_insert(self, doc: str) -> None:
        self.archival_store.append(doc)

    def archival_search(self, keyword: str) -> List[str]:
        kw = keyword.lower()
        return [d for d in self.archival_store if kw in d.lower()]


def kv_cache_bytes(num_tokens: int, layers: int = 32, kv_heads: int = 8, head_dim: int = 128, dtype_bytes: int = 2) -> int:
    return 2 * layers * kv_heads * head_dim * dtype_bytes * num_tokens


def select_hkvd_tokens(deviations: List[float], ratio: float = 0.15) -> List[int]:
    k = max(1, int(round(len(deviations) * ratio)))
    ranked = sorted(range(len(deviations)), key=lambda i: deviations[i], reverse=True)
    return sorted(ranked[:k])


if __name__ == "__main__":
    mgr = MemGPTManager(max_fifo_items=3)
    mgr.working_memory["role"] = "CS329A Study Assistant"
    mgr.archival_insert("CacheBlend recomputes top 15 percent HKVD tokens for fast RAG.")
    evicted = [mgr.push_message(f"Turn {i}") for i in range(5)]
    print(f"Evictions triggered: {evicted} | FIFO={mgr.fifo_queue} | Recall={mgr.recall_store}")
    print(f"Archival hits for 'HKVD': {mgr.archival_search('HKVD')}")

    raw_gb = kv_cache_bytes(100_000) / (1024 ** 3)
    cart_gb = kv_cache_bytes(2_048) / (1024 ** 3)
    print(f"KV Cache 100k={raw_gb:.2f} GB vs Cartridge 2k={cart_gb:.3f} GB ({raw_gb / cart_gb:.1f}x smaller)")
    print(f"HKVD selected indices (top 20%): {select_hkvd_tokens([0.1, 0.9, 0.05, 0.85, 0.2, 0.01, 0.3, 0.02, 0.15, 0.04], 0.2)}")
