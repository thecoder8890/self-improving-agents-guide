# 11 — Interview Questions

### Q1: How would you design an evaluation framework for a production enterprise agent before launch?
**Strong Answer:** Build a 3-tier evaluation pyramid: (1) deterministic unit & trajectory assertions on curated golden scenarios (measuring `pass^k` for reliability, not just `pass@1`), (2) live contamination-free shadow evaluation on recent production tickets tracking **CPST**, P95 latency, and tool-error recovery rate, and (3) periodic blind human-expert grading (GDPval-style) on real end-to-end deliverables to calibrate automated LLM judges.

### Q2: Why is METR's $H_{50}$ time-horizon metric more informative than a raw percentage score on a static benchmark?
**Strong Answer:** Percentage scores saturate near 100% and don't tell you what *length* of autonomous work an agent can handle. Expressing capability in human-equivalent minutes ($H_{50}$ and $H_{80}$) normalizes across task suites, directly informs where human-in-the-loop checkpoints must be placed, and reveals smooth exponential scaling trends over time [32].
