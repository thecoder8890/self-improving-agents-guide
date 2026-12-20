# Module 00 — Prerequisites *(Independent Supplement)*

> **Scope Notice:** This module is an independently authored refresher preparing learners for Stanford CS329A (*Self-Improving AI Agents*). It is not an official CS329A lecture; official prerequisites are CS224N or CS229S (or equivalents) plus proficiency in Python and LLM APIs.

## Learning Objectives

After completing this module, you will be able to:
- Write type-safe, observable, asynchronous Python suitable for multi-step agent harnesses.
- Explain Transformer self-attention, causal masking, and KV-cache memory complexity (essential for Modules 02 and 13).
- Control autoregressive decoding hyperparameters (`temperature`, `top-p`, `top-k`) and understand how sampling diversity drives `pass@k` coverage.
- Formulate agentic tasks as Markov Decision Processes (MDPs) and derive policy gradient, advantage, and clipped PPO objectives (essential for Modules 06–08).
- Compute expectations, cross-entropy, KL divergence, and importance sampling weights by hand and in NumPy.
- Design provider-agnostic LLM client abstractions with deterministic mock backends for offline testing.

## Guide Index

1. [Python for AI Agents](python-for-ai.md)
2. [Transformer Foundations](transformer-foundations.md)
3. [LLM Fundamentals & Decoding](llm-fundamentals.md)
4. [Reinforcement Learning Essentials](reinforcement-learning.md)
5. [Probability & Optimization](probability-and-optimization.md)
6. [LLM API Fundamentals & Tool Schemas](llm-api-fundamentals.md)

## Completion Checklist

- [ ] Can implement a typed, retry-safe Python protocol for LLM providers
- [ ] Can derive scaled dot-product attention and KV-cache memory growth
- [ ] Can explain how temperature controls sampling entropy and `pass@k` diversity
- [ ] Can write the PPO clipped surrogate objective and explain why KL regularization prevents policy collapse
- [ ] Can compute KL divergence and importance weights on discrete distributions
- [ ] Ready to begin [Module 01: Agentic AI Foundations](../01-agentic-ai-foundations/README.md)
