# 09 — Limitations & Challenges

1. **Memory Poisoning & Stale Facts:** If an agent writes an incorrect assumption into long-term working/archival memory, it can corrupt every future session unless memories carry timestamps, provenance, and contradiction resolution.
2. **Offline Distillation Cost (Cartridges):** Self-study training pays an upfront compute cost—economical only when a corpus is queried many times (high read-to-write ratio).
3. **Privacy & Multi-Tenant Isolation:** Shared KV caches (CacheBlend/Cartridges) must strictly isolate tenant data so cross-user prompt leakage or timing side channels cannot occur.
