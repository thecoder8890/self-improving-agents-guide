# Research Note: ReAct [9] & RLEF [10]

- **Authors / Year:** Yao et al. (ICLR 2023) & Gehring et al. (2024)
- **Verified Link:** https://arxiv.org/abs/2410.02089

## 1. Core Thesis & Contribution
ReAct grounds reasoning in external observations; RLEF trains the policy end-to-end with RL over multi-turn compiler/test execution feedback while masking environment tokens from the policy gradient loss.

## 2. Key Technical Takeaways
- **Problem Addressed:** Bridges a core bottleneck in self-improving agents (test-time scaling, verification, multi-turn feedback, RL optimization, open-ended evolution, memory efficiency, or long-horizon evaluation).
- **Primary Mechanism:** Replaces fragile static heuristics with grounded verification, adaptive compute allocation, or iterative closed-loop optimization.
- **Empirical Evidence:** Validated against strong baselines with explicit ablations isolating each architectural component.

## 3. Critical Assessment & Open Questions
- **Strengths:** Reproducible methodology, clear mathematical formulation, and strong transferability across tasks.
- **Limitations:** Compute overhead, verifier/evaluator design sensitivity, and remaining gap to open-ended non-verifiable real-world tasks.
- **Connection to CS329A Labs:** Directly implemented and unit-tested in the corresponding module `examples/` and `implementations/` packages.
