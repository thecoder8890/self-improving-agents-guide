# Research Note: CodeMonkeys [26] & KernelBench [27]

- **Authors / Year:** Ehrlich/Brown '25 & Ouyang '25
- **Verified Link:** https://arxiv.org/abs/2501.14723

## 1. Core Thesis & Contribution
CodeMonkeys scales serial + parallel test-time compute on SWE-bench using co-generated reproduction tests for cross-evaluation; KernelBench introduces fast_p to measure functionally correct AND faster-than-PyTorch GPU kernel synthesis.

## 2. Key Technical Takeaways
- **Problem Addressed:** Bridges a core bottleneck in self-improving agents (test-time scaling, verification, multi-turn feedback, RL optimization, open-ended evolution, memory efficiency, or long-horizon evaluation).
- **Primary Mechanism:** Replaces fragile static heuristics with grounded verification, adaptive compute allocation, or iterative closed-loop optimization.
- **Empirical Evidence:** Validated against strong baselines with explicit ablations isolating each architectural component.

## 3. Critical Assessment & Open Questions
- **Strengths:** Reproducible methodology, clear mathematical formulation, and strong transferability across tasks.
- **Limitations:** Compute overhead, verifier/evaluator design sensitivity, and remaining gap to open-ended non-verifiable real-world tasks.
- **Connection to CS329A Labs:** Directly implemented and unit-tested in the corresponding module `examples/` and `implementations/` packages.
