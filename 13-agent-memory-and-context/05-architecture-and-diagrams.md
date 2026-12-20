# 05 — Architecture & Diagrams

## MemGPT Virtual Context Hierarchy

```mermaid
flowchart TD
    U["User / Environment Event"] --> MC["Main Context (RAM)<br/>System Prompt + Working Memory + FIFO Queue"]
    MC -- "core_memory_replace()" --> MC
    MC -- "archival_memory_search/insert()" --> AS["Archival Storage (Disk)<br/>Vector DB / Long-Term Knowledge"]
    MC -- "recall_memory_search()" --> RS["Recall Storage (Disk)<br/>Full Event & Chat History"]
    MC -- "Token Usage > 70%" --> EV["FIFO Eviction + Summary Flush"]
    EV --> RS
```

## CacheBlend vs. Full Prefill vs. Naive KV Reuse

```mermaid
flowchart LR
    C["Retrieved RAG Chunks<br/>[Chunk A, Chunk B, Chunk C]"] --> F["Full Prefill<br/>High Quality, Slow TTFT"]
    C --> N["Naive KV Concat<br/>Fast TTFT, Broken Cross-Attention"]
    C --> CB["CacheBlend (Top-15% HKVD)<br/>Near-Full Quality + 2-3x Faster TTFT"]
```
