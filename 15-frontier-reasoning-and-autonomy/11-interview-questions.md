# 11 — Interview Questions

### Q1: How can you apply the "neuro-symbolic verifier" paradigm outside pure mathematics?
**Strong Answer:** Anywhere you can formalize invariants: SQL schema & type checkers, JSON/OpenAPI contract validators, static security analyzers (Semgrep/CodeQL), financial double-entry ledger balance assertions (`sum(debits) == sum(credits)`), and TLA+ distributed-state model checkers. Let the LLM handle creative proposal and let deterministic symbolic checkers prune invalid states.

### Q2: What is the biggest unsolved barrier to truly continually self-improving production agents?
**Strong Answer:** Combining **catastrophic-forgetting-resistant continual learning** with **reliable verification in non-verifiable domains**. Today we rely mostly on inference-time search and external memory updates because live online weight updates risk silent capability regressions and reward hacking.
