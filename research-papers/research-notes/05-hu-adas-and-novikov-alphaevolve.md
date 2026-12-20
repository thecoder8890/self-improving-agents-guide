# Research Note: ADAS [20] & AlphaEvolve [22]

- **Authors / Year:** Hu et al. (ICLR 2025) & Novikov et al. (2025)
- **Verified Link:** https://arxiv.org/abs/2506.13131

## 1. Core Thesis & Contribution
Moves self-improvement into Turing-complete code space: ADAS evolves agent scaffolds in a growing archive, while AlphaEvolve combines Gemini Flash/Pro diff mutations with island MAP-Elites and deterministic evaluation cascades to beat Strassen's 1969 4x4 matrix multiplication bound and optimize Google data centers.

## 2. Key Technical Takeaways
- **Problem Addressed:** Bridges a core bottleneck in self-improving agents (test-time scaling, verification, multi-turn feedback, RL optimization, open-ended evolution, memory efficiency, or long-horizon evaluation).
- **Primary Mechanism:** Replaces fragile static heuristics with grounded verification, adaptive compute allocation, or iterative closed-loop optimization.
- **Empirical Evidence:** Validated against strong baselines with explicit ablations isolating each architectural component.

## 3. Critical Assessment & Open Questions
- **Strengths:** Reproducible methodology, clear mathematical formulation, and strong transferability across tasks.
- **Limitations:** Compute overhead, verifier/evaluator design sensitivity, and remaining gap to open-ended non-verifiable real-world tasks.
- **Connection to CS329A Labs:** Directly implemented and unit-tested in the corresponding module `examples/` and `implementations/` packages.
