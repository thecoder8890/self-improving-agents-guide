# 01 — Conceptual Foundations: Self-Training & STaR

## 1. Plain-Language Intuition

Suppose you have 10,000 math problems with final answers, but **zero** human-written step-by-step solutions. Can a language model teach itself how to reason?

**STaR (*Self-Taught Reasoner*, Zelikman et al., 2022 [17])** answers yes using an intuitive two-part loop:
1. **Generate & Filter (Rejection Sampling):** Ask the model to solve all problems with Chain-of-Thought; keep only the reasoning traces whose final answer matches the ground truth.
2. **Rationalization:** For problems the model got *wrong*, give it the ground-truth answer as a hint (*"Hint: the answer is 42. Explain step by step how to arrive at 42."*). Keep those hinted rationales, strip the hint, and fine-tune the **original base model** on all collected correct + rationalized traces.

Repeating this outer loop allows a model to bootstrap progressively stronger reasoning from its own successful thoughts.
