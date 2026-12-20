# 01 — Conceptual Foundations: Tool Use, ReAct & Execution Feedback

## 1. Plain-Language Intuition

Pure Chain-of-Thought (CoT) reasoning operates in a vacuum: if a model misremembers an API signature, makes a 12-digit arithmetic error, or forgets an edge case in a sorting routine, it has no way to check reality. Conversely, pure tool-calling without reasoning (`Act-only`) blindly fires commands without planning, tracking subgoals, or diagnosing why a tool returned an error.

**ReAct** (*Reason + Act*, Yao et al. [9]) interleaves free-form internal reasoning (`Thought`) with external tool invocations (`Action`) and grounded results (`Observation`). **RLEF** (*Reinforcement Learning from Execution Feedback*, Gehring et al. [10]) takes the next leap: instead of merely prompting a frozen model to react to stack traces, it trains the LLM end-to-end with reinforcement learning over multi-turn coding interactions so the model learns *how* to debug, interpret compiler errors, and converge to passing code within a tight turn budget.

## 2. Core Terminology Defined First

- **Augmented Action Space ($\hat{\mathcal{A}} = \mathcal{A} \cup \mathcal{L}$):** Combines external environment actions $\mathcal{A}$ (which alter external state or fetch observations) with internal language thoughts $\mathcal{L}$ (which alter only the agent's context/working memory).
- **Execution Feedback:** Deterministic runtime signals—compiler errors, tracebacks, stdout/stderr, unit-test pass/fail counts, or timeout alerts—returned by executing model-generated code.
- **Sandboxing:** Running untrusted model-generated code inside an isolated environment (container, microVM, restricted AST/subprocess with CPU/memory/network limits) so buggy or malicious code cannot harm the host.
- **Multi-Turn RL Grounding:** Optimizing an LLM policy across $K$ sequential `(code -> execute -> observe error -> repair)` turns rather than single-shot `pass@1`.
