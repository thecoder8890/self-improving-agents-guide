# 08 — Real-World Applications

1. **Automated Code Review & Patch Ranking:** Combining static linters, unit-test execution, and a distilled cross-encoder verifier (Weaver-style) ranks candidate pull requests before human review.
2. **Mathematical & Financial Calculation Auditing:** Process Reward Models catch sign errors, unit mismatches, and intermediate formula slips in multi-step financial underwriting or pricing derivations rather than trusting final numbers alone.
3. **KYC & Regulatory Compliance Ensembling:** Aggregating multiple specialized weak verifiers (OCR confidence, template-layout check, sanctions fuzzy-match, LLM rubric judge) via calibrated log-odds outperforms any single monolithic LLM judge.
4. **Dense Reward Shaping for RLVR:** Auto-annotated PRMs (Math-Shepherd [8]) provide step-level credit assignment for training reasoning models with PPO/GRPO.
