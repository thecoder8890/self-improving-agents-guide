# 08 — Real-World Applications

## 1. Autonomous Software Engineering
Coding agents localize bugs across repositories, edit multi-file patches, run unit tests inside isolated containers, read stack traces, and iterate until tests pass (e.g., CodeMonkeys [26] on SWE-bench Verified). Verification is crisp because compilers and test suites provide deterministic execution feedback.

## 2. STEM Research & Algorithmic Discovery
Self-improving agents formulate mathematical conjectures, synthesize fast algorithms, and optimize GPU kernels or data-center schedulers (e.g., AlphaEvolve [22] recovering 0.7% of Google's worldwide compute via Borg scheduling heuristics and discovering a 48-multiplication algorithm for $4 \times 4$ complex matrices; KernelBench [27] for CUDA synthesis).

## 3. Financial Services, Payments & KYC Verification
In regulated enterprise domains, bounded autonomous agents with strict **human-in-the-loop (HITL)** approval gates excel at:
- **KYC Document Verification:** Orchestrating OCR, visual tampering classifiers, sanctions-list API lookups, and rule-based compliance verifiers before escalating anomalous cases to human analysts.
- **Payments & Fraud Triage:** Running deterministic SQL/graph queries to assemble transaction histories, cross-checking velocity rules, and drafting auditable Suspicious Activity Report (SAR) narratives.

## 4. Robotics & Embodied Multimodal Agents
Multimodal agents map visual observations and natural-language goals to low-level control policies, using physical environment outcomes as feedback (covered in Lecture 19, synthesized in Module 15).
