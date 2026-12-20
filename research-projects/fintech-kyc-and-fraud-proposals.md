# FinTech, Payments, Fraud & Multimodal KYC Research Proposals (01–03)

## Proposal 01: Weaver-KYC — Ensembling Weak Multimodal Verifiers for KYC Document Tampering Detection
- **Motivation:** Single vision-language models suffer high false-positive/false-negative rates on subtle ID/passport tampering (font mismatches, Error Level Analysis anomalies, MRZ checksum errors, metadata inconsistencies).
- **Hypothesis:** Applying **Weaver** [5] weak-verifier ensembling over 5 orthogonal weak checks (ELA forensics, MRZ/checksum deterministic parser, OCR-layout consistency, VLM visual judge, and EXIF/compression artifact scorer) will shrink the generation-verification gap and outperform any single frontier VLM while providing auditable regulatory evidence.
- **Methodology & Metrics:** Evaluate ROC-AUC, F1, false-accept rate at 99% recall, and calibration ECE across clean vs. tampered synthetic/public ID datasets; ablate unweighted voting vs. latent-weighted Weaver aggregation.
- **Production Integration:** Deploy behind a FastAPI + Spring Boot KYC pipeline with deterministic fallback and HITL escalation for borderline confidence scores.

## Proposal 02: RLEF-Pay — Execution-Grounded Agents for Payment Reconciliation & Fraud Triage
- **Motivation:** Failed cross-border wire/ACH settlements and suspicious-activity investigations require multi-hop SQL/ledger queries, sanctions checks, and rule lookups—where hallucinations carry direct financial and regulatory penalties.
- **Hypothesis:** Training a multi-turn ReAct agent with **RLEF** [10] (masking tool/SQL outputs from policy loss) and **DAPO** [19] against a deterministic banking sandbox simulator will dramatically improve `pass^5` reliability and reduce Cost Per Solved Task (CPST) compared to prompted frontier models.
- **Metrics:** `pass@1`, `pass^5`, CPST, unauthorized-tool attempt rate (must be 0%), and HITL escalation precision.

## Proposal 03: AlphaEvolve-Fraud — Evolutionary Discovery of Low-Latency Fraud Heuristics
- **Motivation:** Real-time card/UPI/wire fraud scoring requires sub-20ms P99 latency, making inline LLM calls impossible—yet human fraud analysts update rule engines slowly against evolving attack patterns.
- **Hypothesis:** Using an **AlphaEvolve** [22] offline loop (LLM diff mutations + island MAP-Elites + 2-stage evaluation cascade: syntax/latency check $\to$ historical fraud backtest precision@recall) can automatically discover interpretable, sub-5ms Python/SQL fraud features and rule ensembles that outperform hand-tuned baselines.
- **Metrics:** Precision at 95% recall, P99 scoring latency (<5ms), drift resilience on out-of-time test months.
