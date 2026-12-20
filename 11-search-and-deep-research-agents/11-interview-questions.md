# 11 — Interview Questions

### Q1: How is Agentic RAG (Search-o1 / Deep Research) fundamentally different from classic RAG?
**Strong Answer:** Classic RAG is a static 1-shot pipeline: embed user query $\to$ top-$k$ chunks $\to$ generate. Agentic RAG puts retrieval *inside the reasoning loop*: the model decides when it has a knowledge gap, formulates targeted sub-queries across multiple hops, distills retrieved documents via a Reason-in-Documents pass to prevent context pollution, and verifies whether evidence is sufficient before answering.

### Q2: How would you adapt AlphaCode's behavioral clustering to a production SQL-generation agent?
**Strong Answer:** Generate $N$ candidate SQL queries, filter out syntax/schema errors via `EXPLAIN` or read-only execution on a sandboxed replica, group surviving queries by their canonicalized result-set hash (behavioral signature), and select the top-scoring cluster using a lightweight verifier/scoring model that checks row-count sanity and join semantics.
