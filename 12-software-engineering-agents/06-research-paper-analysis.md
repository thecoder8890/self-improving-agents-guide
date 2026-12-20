# 06 — Research Paper Analysis

## 1. CodeMonkeys (Ehrlich, Brown et al., 2025) [26]
- **Link:** `https://arxiv.org/abs/2501.14723`
- **Key Findings:** Scaling both serial refinement turns and parallel trajectories yields steady gains on SWE-bench Verified (reaching 57.4% with a combined ensemble of Claude 3.5 Sonnet and DeepSeek-R1/o1-class selection). Critically, **generated tests** provide a scalable, model-independent verifier that unlocks parallel compute scaling.

## 2. KernelBench (Ouyang et al., 2025) [27]
- **Link:** `https://arxiv.org/abs/2502.10517`
- **Key Findings:** Frontier LLMs struggle on out-of-the-box GPU kernel synthesis (`fast_1` under 20% on many tasks initially), but iterative execution + compiler/profiler feedback measurably lifts both correctness (`fast_0`) and speed (`fast_1`).

## 3. LLM Optimizers via Agent-System Interfaces (Wei et al., 2024) [28]
- **Link:** `https://arxiv.org/abs/2410.15625`
- **Key Findings:** Framing agentic engineering around clean **Agent-System Interfaces**—decoupling the LLM optimizer from environment plumbing and supplying structured diagnostic feedback—improves optimization quality across diverse system domains.
