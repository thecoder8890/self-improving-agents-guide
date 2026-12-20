# Core CS329A Research Proposals (04–10)

## Proposal 04: Compute-Optimal Adaptive Branching Under Latency SLAs
- **Core Idea:** Extend Snell et al. [3] and AB-MCTS [16] with an explicit wall-clock deadline constraint; learn a lightweight difficulty router that chooses single-shot, parallel voting, or tree search per prompt.

## Proposal 05: DAPO vs. GRPO Ablation on 3B–7B Tool-Using Models
- **Core Idea:** Replicate DAPO's four modifications [19] (Clip-Higher, Dynamic Sampling, Token-Level Loss, Overlong Shaping) on an open 3B–7B model trained on verifiable Python/SQL tool environments and track entropy collapse curves.

## Proposal 06: Cost-Aware MAP-Elites ADAS
- **Core Idea:** Upgrade ADAS [20] with a multi-objective MAP-Elites grid indexed by `(token_cost_bin, latency_bin)` to discover an explicit Pareto frontier of agent architectures rather than unconstrained high-cost ensembles.

## Proposal 07: CodeMonkeys-Lite for Enterprise Monorepos
- **Core Idea:** Measure the marginal SWE-bench accuracy gain of $K \in \{1, 2, 4, 8\}$ parallel trajectories and cross-test filtering [26] to identify the optimal cost/accuracy knee for CI-integrated PR bots.

## Proposal 08: Hybrid Cartridges + CacheBlend for Dynamic Regulatory QA
- **Core Idea:** Mount a static **Cartridge** [29] for foundational regulations (e.g., Basel III / RBI / PCI-DSS) and fuse live retrieved daily amendments via **CacheBlend** [31], benchmarking TTFT and multi-hop QA F1.

## Proposal 09: Measuring $H_{50}$ and `pass^k` Decay in Tool-Use Agents
- **Core Idea:** Construct a parametric multi-step tool benchmark with controllable horizon $T \in [2, 40]$, empirically fit METR's logistic horizon curve [32], and measure how adding self-verification shifts $H_{50}$ and $H_{80}$.

## Proposal 10: Autoformalization-Verified Enterprise Policy Engines
- **Core Idea:** Pair a Constitutional AI [11] policy author with a formal SMT/Z3 or Lean verifier [Module 15] to translate natural-language compliance policies into formally verified guardrails and measure autoformalization fidelity.
