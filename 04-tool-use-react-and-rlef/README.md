# Module 04 — Tool-Using Agents, ReAct & RLEF

**Official CS329A Alignment:** Lecture 4 — *Learning from Feedback with Tools/Code* (Fri Oct 3, 2025; YouTube Part 4, 1:11:13)  
**Prerequisites:** [Module 03: Verification & Reward Models](../03-verification-and-reward-models/README.md)

## Learning Objectives

After completing this module, you will be able to:
1. Explain how **ReAct** [9] synergizes verbal reasoning (`Thought`) with grounded external actions (`Action` / `Observation`) to cut hallucination and recover from environment errors.
2. Design safe, sandboxed tool-execution interfaces with structured schemas, timeouts, and error serialization.
3. Derive **RLEF (Reinforcement Learning from Execution Feedback)** [10] and explain how end-to-end multi-turn RL on compiler/unit-test feedback outperforms single-turn code generation and naive inference-only repair.
4. Contrast inference-only tool feedback (ReAct, Reflexion) against weight-updating execution RL (RLEF).
5. Implement and unit-test an offline ReAct + sandboxed Python execution-feedback loop.

## Module Contents

| File | Topic |
|---|---|
| [01-conceptual-foundations.md](01-conceptual-foundations.md) | Why grounding reasoning in external tools eliminates parametric hallucination |
| [02-detailed-explanation.md](02-detailed-explanation.md) | ReAct trajectories, function calling, sandboxing, and multi-turn RLEF |
| [03-mathematical-foundations.md](03-mathematical-foundations.md) | Augmented action spaces, multi-turn RLEF MDP, and KL-regularized PPO/GRPO objective |
| [04-algorithms.md](04-algorithms.md) | ReAct execution loop and RLEF multi-turn rollout + policy update algorithm |
| [05-architecture-and-diagrams.md](05-architecture-and-diagrams.md) | Mermaid diagrams for ReAct vs. CoT vs. Act and the RLEF training loop |
| [06-research-paper-analysis.md](06-research-paper-analysis.md) | Structured analysis of Yao et al. (ReAct) [9] and Gehring et al. (RLEF) [10] |
| [07-practical-implementation.md](07-practical-implementation.md) | Walkthrough of `examples/react_rlef_lab.py` and unit tests |
| [08-real-world-applications.md](08-real-world-applications.md) | Coding copilots, data-analysis sandboxes, SQL/API agents, and MCP tools |
| [09-limitations-and-challenges.md](09-limitations-and-challenges.md) | Tool misuse, sandbox escapes, observation noise, and multi-turn credit assignment |
| [10-practice-questions.md](10-practice-questions.md) | 10 MCQs, 5 short-answer, 3 math problems, 2 coding exercises, 1 research discussion |
| [11-interview-questions.md](11-interview-questions.md) | 5 interview questions on ReAct, sandboxing, and RLEF |
| [12-summary-and-cheatsheet.md](12-summary-and-cheatsheet.md) | Quick reference equations and operational checklist |
| [references.md](references.md) | Verified Lecture 4 (Tools/Code) references |
