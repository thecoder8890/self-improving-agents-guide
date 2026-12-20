from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, List


@dataclass(frozen=True)
class MemoryEntry:
    key: str
    content: str
    memory_type: str  # "episodic", "semantic", "procedural"
    timestamp: int


@dataclass
class TieredMemoryAgent:
    fifo_limit: int = 4
    working_memory: Dict[str, str] = field(default_factory=dict)
    fifo: List[str] = field(default_factory=list)
    recall: List[str] = field(default_factory=list)
    archival: List[MemoryEntry] = field(default_factory=list)
    _clock: int = 0

    def observe(self, message: str) -> bool:
        self._clock += 1
        self.fifo.append(message)
        if len(self.fifo) > self.fifo_limit:
            half = len(self.fifo) // 2
            self.recall.extend(self.fifo[:half])
            self.fifo = self.fifo[half:]
            return True
        return False

    def store(self, key: str, content: str, memory_type: str = "semantic") -> MemoryEntry:
        self._clock += 1
        entry = MemoryEntry(key, content, memory_type, self._clock)
        self.archival.append(entry)
        return entry

    def retrieve(self, query: str, memory_type: str | None = None) -> List[MemoryEntry]:
        q_tokens = set(query.lower().split())
        scored = []
        for e in self.archival:
            if memory_type and e.memory_type != memory_type:
                continue
            overlap = len(q_tokens & set((e.key + " " + e.content).lower().split()))
            if overlap > 0:
                scored.append((overlap, e.timestamp, e))
        scored.sort(key=lambda x: (x[0], x[1]), reverse=True)
        return [e for _, _, e in scored]
