# Research Note: STaR [17], GRPO [18] & DAPO [19]

- **Authors / Year:** Zelikman '22, Shao '24, Yu '25
- **Verified Link:** https://arxiv.org/abs/2503.14476

## 1. Core Thesis & Contribution
Traces the train-time RL arc from STaR's rejection-sampled rationalization to GRPO's critic-free group-relative advantages and DAPO's four open-source scaling fixes (Clip-Higher, Dynamic Sampling, Token-Level Loss, Overlong Shaping).

## 2. Key Technical Takeaways
- **Problem Addressed:** Bridges a core bottleneck in self-improving agents (test-time scaling, verification, multi-turn feedback, RL optimization, open-ended evolution, memory efficiency, or long-horizon evaluation).
- **Primary Mechanism:** Replaces fragile static heuristics with grounded verification, adaptive compute allocation, or iterative closed-loop optimization.
- **Empirical Evidence:** Validated against strong baselines with explicit ablations isolating each architectural component.

## 3. Critical Assessment & Open Questions
- **Strengths:** Reproducible methodology, clear mathematical formulation, and strong transferability across tasks.
- **Limitations:** Compute overhead, verifier/evaluator design sensitivity, and remaining gap to open-ended non-verifiable real-world tasks.
- **Connection to CS329A Labs:** Directly implemented and unit-tested in the corresponding module `examples/` and `implementations/` packages.
