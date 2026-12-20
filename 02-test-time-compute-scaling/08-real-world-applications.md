# 08 — Real-World Applications

1. **Cost-Effective Small-Model Amplification:** Serving a 7B–8B model with 5–16 parallel samples plus a deterministic unit-test verifier frequently beats a single call to a frontier 100B+ model at lower dollar cost [1][3].
2. **Automated Software Engineering & SQL Synthesis:** Generating multiple candidate patches or SQL queries and executing them against a test harness or read-only database replica eliminates syntax and logic errors before a human sees the output.
3. **High-Stakes Financial & Compliance Extraction:** Running Self-Consistency (e.g., $N = 5$ independent extractions with majority vote + deterministic schema/checksum validation) catches sporadic OCR or reasoning slips on KYC forms, wire instructions, and regulatory filings.
4. **Adaptive API Routing:** Enterprise gateways route simple queries to greedy 1-shot calls and escalate high-uncertainty queries to Best-of-N or PRM-guided search to meet strict p95 latency SLAs.
