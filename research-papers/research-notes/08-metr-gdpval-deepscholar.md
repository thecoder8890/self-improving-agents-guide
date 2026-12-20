# Research Note: METR [32], GDPval [33] & DeepScholar-Bench [34]

- **Authors / Year:** Kwa '25, Patwardhan '25, Patel '25
- **Verified Link:** https://arxiv.org/abs/2503.14499

## 1. Core Thesis & Contribution
Redefines agent evaluation around human task-completion time horizons (H_50 doubling ~every 7 months), economically valuable multi-profession deliverables (GDPval), and live contamination-free research synthesis (DeepScholar-Bench).

## 2. Key Technical Takeaways
- **Problem Addressed:** Bridges a core bottleneck in self-improving agents (test-time scaling, verification, multi-turn feedback, RL optimization, open-ended evolution, memory efficiency, or long-horizon evaluation).
- **Primary Mechanism:** Replaces fragile static heuristics with grounded verification, adaptive compute allocation, or iterative closed-loop optimization.
- **Empirical Evidence:** Validated against strong baselines with explicit ablations isolating each architectural component.

## 3. Critical Assessment & Open Questions
- **Strengths:** Reproducible methodology, clear mathematical formulation, and strong transferability across tasks.
- **Limitations:** Compute overhead, verifier/evaluator design sensitivity, and remaining gap to open-ended non-verifiable real-world tasks.
- **Connection to CS329A Labs:** Directly implemented and unit-tested in the corresponding module `examples/` and `implementations/` packages.
