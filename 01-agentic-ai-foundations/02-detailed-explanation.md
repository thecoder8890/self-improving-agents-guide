# 02 — Detailed Theoretical Explanation

## 1. Motivation & Historical Arc

For the first four years of the LLM era (2020–2024), capability progress was dominated by **pre-training scaling laws**: larger models trained on more web tokens yielded predictable drops in cross-entropy loss. By 2024–2025, two bottlenecks emerged:
1. **Data exhaustion:** High-quality public human text is finite, while complex reasoning, scientific discovery, and multi-file software engineering require interactive trial-and-error rarely captured in static web corpora.
2. **Single-pass ceiling:** A fixed-depth Transformer performs a bounded amount of computation per generated token. Asking it to emit a 200-line bug-free algorithm or a competition math proof in one shot is structurally brittle.

CS329A frames the next scaling paradigm: **closed-loop self-improvement**. Rather than waiting for more human-written training data, agents generate experience by interacting with themselves and verifiable environments, then convert that experience into stronger test-time decisions and better post-trained policies.

## 2. Anatomy of an Autonomous Agent

An agentic system couples four functional subsystems around a base LLM policy $\pi_\theta$:

1. **Reasoning & Planning Engine:** Decomposes goals, maintains hypotheses, and chooses whether to think further, invoke a tool, or terminate.
2. **Action & Tool Interface:** Translates structured model intents into safe, sandboxed calls against external tools (code execution, search, file editors, APIs).
3. **Verification & Feedback Layer:** Evaluates candidate actions or full solutions using deterministic execution checks, unit tests, symbolic solvers, or learned reward models.
4. **Memory & Adaptation Layer:** Manages bounded working context, retrieves long-term episodic/semantic knowledge, and (in train-time loops) curates training data for SFT/RL or mutates code archives.

## 3. Single-Agent vs. Multi-Agent Architectures

- **Single-Agent Systems:** One policy handles planning, execution, and self-critique within a unified context window. Advantages: minimal coordination overhead, full shared state, easier to optimize end-to-end with RL.
- **Multi-Agent Systems:** Separate specialized roles (e.g., *Planner*, *Coder*, *Tester/Verifier*, *Reviewer*) communicate via structured messages or shared artifacts. Advantages: clean separation of concerns, independent context budgets, heterogeneous model routing (e.g., small fast model for generation + strong model for verification), and resistance to confirmation bias when generator and critic are decoupled.
- **Rule of Thumb:** Start with a single well-verified agent loop; introduce multi-agent roles only when context pollution, specialized tool permissions, or independent verification genuinely require isolation.

## 4. Human-in-the-Loop (HITL) & Bounded Autonomy

Autonomy is not binary. Production and research agents operate along a **trust spectrum**:
- **Level 1 (Advisory):** Agent proposes plans/diffs; human executes.
- **Level 2 (Sandboxed Execution):** Agent runs code/tests autonomously in ephemeral containers; human approves merges or external side effects.
- **Level 3 (Policy-Gated Autonomy):** Agent executes reversible actions freely and pauses for explicit human sign-off only on irreversible, high-cost, or security-sensitive actions (financial transfers, production deploys, data deletion).

## 5. How Module 01 Connects to the Rest of CS329A

Every subsequent module deepens one component of this core loop:
- **Modules 02–03** optimize *search and verification* at test time.
- **Modules 04–06** add *grounded tools, AI feedback, and multi-step tree planning*.
- **Modules 07–10** turn verified trajectories into *permanent weight updates (STaR/GRPO/DAPO)* and *code-level evolution (ADAS/AlphaEvolve)*.
- **Modules 11–14** apply these principles to *deep research, software engineering, memory, and long-horizon evaluation*.
