# 02 — Detailed Theoretical Explanation

## 1. Post-Training Shift: Chatbots vs. Agents
- **Chatbot Post-Training:** Prompt $x \to$ single response $y \to$ human preference reward $r(x, y)$.
- **Agent Post-Training:** Multi-turn POMDP $(s_0, a_0, o_1, \dots, s_T)$ where actions invoke tools, compilers, browsers, or APIs, observations are stochastic/noisy, and rewards are delayed and sparse. Key unlocks: synthetic environment generation, execution-masked RL (RLEF/GRPO), and recovery training from error trajectories.

## 2. Neuro-Symbolic Formal Reasoning (AlphaGeometry / AlphaProof / IMO)
Pure neural LLMs struggle to guarantee 100% rigor across 50-step Olympiad proofs. Neuro-symbolic architectures split the labor:
- **Neural Policy:** Proposes high-leverage creative steps (e.g., adding an auxiliary point in Euclidean geometry, or proposing a tactic in Lean 4).
- **Symbolic Verifier:** Deterministically deduces all logical consequences (DDAR engine in AlphaGeometry; Lean kernel in AlphaProof), providing an **exact, ungameable reward signal** for RL and tree search.

## 3. Vision-Language-Action (VLA) Robotics
Physical robots face continuous action spaces ($a_t \in \mathbb{R}^d$), partial occlusion, and irreversible safety stakes. Modern generalist robot policies (e.g., $\pi_0$ / Physical Intelligence) combine a VLM backbone (semantic understanding and task decomposition) with a continuous **flow-matching / diffusion action head** generating smooth, high-frequency motor trajectories (50 Hz).

## 4. Open Research Frontiers (Lecture 20)
1. **Continual Learning:** Updating agent weights/memory online from experience without catastrophic forgetting.
2. **Beyond Verifiable Domains:** Extending RL self-improvement from math/code (easy verifiers) to open-ended design, strategy, medicine, and scientific taste.
3. **Multi-Agent Coordination & Security:** Preventing collusion, prompt-injection cascades, and misaligned emergent equilibria when thousands of autonomous agents interact.
