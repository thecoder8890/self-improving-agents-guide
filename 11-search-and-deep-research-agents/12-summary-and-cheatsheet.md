# 12 — Summary & Cheatsheet

- **AlphaCode [23]:** Massive sampling ($10^6$) $\to$ public-test filter $\to$ synthetic-input **behavioral clustering** $\to$ largest cluster selection.
- **AlphaCode 2 [24]:** Adds Gemini Pro + learned scoring model $S(C_k) = \sum_{p \in C_k} \exp(\beta s_\psi(p))$ $\to$ 85th percentile on Codeforces.
- **Search-o1 [25]:** Dynamic `<search_query>` triggers inside CoT + **Reason-in-Documents (RiD)** distillation to keep reasoning clean across multi-hop search.
