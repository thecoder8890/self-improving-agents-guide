# Module 08 — Train-Time RL Scaling: DeepSeekMath, GRPO & DAPO

**Official CS329A Alignment:** Lecture 6 — *Train Time Scaling/Scaling RL* (Fri Oct 10, 2025; YouTube Part 6, 1:12:39)  
**Prerequisites:** [Module 07: Self-Training & STaR](../07-self-training-and-star/README.md)

## Learning Objectives

After completing this module, you will be able to:
1. Explain why **PPO**'s learned value (critic) network creates massive GPU memory and credit-assignment overhead in LLM reasoning RL.
2. Derive **GRPO (Group Relative Policy Optimization)** from *DeepSeekMath* [18]: critic-free group-normalized advantages and the unbiased non-negative KL estimator.
3. Diagnose **entropy collapse**, zero-gradient groups, and length bias in long-CoT RL.
4. Derive all four innovations of **DAPO** [19]: **Clip-Higher** ($\epsilon_{\text{low}}, \epsilon_{\text{high}}$), **Dynamic Sampling**, **Token-Level Policy Gradient Loss**, and **Overlong Reward Shaping**.
5. Implement and unit-test GRPO and DAPO advantage + clipped surrogate loss computation from scratch in Python.

## Module Contents

| File | Topic |
|---|---|
| [01-conceptual-foundations.md](01-conceptual-foundations.md) | From PPO to critic-free GRPO to long-CoT DAPO |
| [02-detailed-explanation.md](02-detailed-explanation.md) | DeepSeekMath findings, GRPO mechanics, and DAPO's four stability fixes |
| [03-mathematical-foundations.md](03-mathematical-foundations.md) | Exact GRPO & DAPO equations with step-by-step numerical examples |
| [04-algorithms.md](04-algorithms.md) | GRPO and DAPO training step pseudocode, edge cases, and failure scenarios |
| [05-architecture-and-diagrams.md](05-architecture-and-diagrams.md) | Mermaid diagrams comparing PPO vs. GRPO vs. DAPO pipelines |
| [06-research-paper-analysis.md](06-research-paper-analysis.md) | Structured analysis of DeepSeekMath [18] and DAPO [19] |
| [07-practical-implementation.md](07-practical-implementation.md) | Walkthrough of `examples/grpo_dapo_lab.py` and unit tests |
| [08-real-world-applications.md](08-real-world-applications.md) | Reasoning model post-training (RLVR), math/code RL, and verifiable enterprise agents |
| [09-limitations-and-challenges.md](09-limitations-and-challenges.md) | Verifiable-reward bottleneck, rollout throughput, and reward-length correlation |
| [10-practice-questions.md](10-practice-questions.md) | 10 MCQs, 5 short-answer, 3 math problems, 2 coding exercises, 1 research discussion |
| [11-interview-questions.md](11-interview-questions.md) | 5 deep RL interview questions on PPO, GRPO, and DAPO |
| [12-summary-and-cheatsheet.md](12-summary-and-cheatsheet.md) | Side-by-side equation cheatsheet |
| [references.md](references.md) | Verified Lecture 6 (GRPO/DAPO) references |
