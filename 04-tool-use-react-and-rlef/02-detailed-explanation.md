# 02 — Detailed Theoretical Explanation

## 1. ReAct: Synergizing Reasoning and Acting (Yao et al., 2022/ICLR 2023) [9]

Prior to ReAct, reasoning (CoT) and acting (tool/environment policies) were studied separately. Yao et al. unified them into a single autoregressive trajectory:
- **How Reasoning Helps Acting:** Thoughts decompose high-level goals, track progress, handle exceptions when a search query returns empty, and decide when to stop.
- **How Acting Helps Reasoning:** Observations inject up-to-date external facts into the reasoning chain, preventing hallucination propagation.
- **Empirical Error Breakdown (HotpotQA, Yao et al. [9]):** In human error analysis of PaLM-540B trajectories, pure CoT suffered **56% hallucination** on failed cases (and 14% hallucinated reasoning even on "correct" answers), whereas ReAct reduced hallucination on failures to **0%** and achieved **94% true-positive** grounded reasoning traces on successes [9]. ReAct's main failure mode shifted instead to reasoning loops (47%) and empty search results (23%).

## 2. Function Calling, Tool Reliability & Sandboxing

In modern production and research agents, free-text action parsing (`Action: Search[query]`) is replaced by typed JSON function calling, paired with three engineering layers:
1. **Strict Schema Validation:** Reject malformed arguments before execution and return crisp validation errors as observations.
2. **Isolation & Resource Quotas:** Enforce wall-clock timeouts (e.g., 2–5s), memory caps, read-only filesystems, and disabled network egress for code execution tools.
3. **Model Context Protocol (MCP) *(Supplementary)*:** Standardizes tool discovery (`tools/list`) and invocation (`tools/call`) across heterogeneous tool servers (detailed in Module 16).

## 3. RLEF: Grounding Code LLMs in Execution Feedback (Gehring et al., 2024/2025) [10]

Prompted LLMs often fail to genuinely improve across multiple turns of compiler feedback—they repeat the same bug, hallucinate fixes, or degrade working logic. **RLEF** [10] fixes this at training time:
- **Multi-Turn Environment:** Given a coding problem and public test cases, the model generates a solution (Turn 1), receives execution feedback (pass/fail, traceback, mismatched output), and gets up to $T$ turns (e.g., $T = 3$) to repair it.
- **Terminal Verification Reward:** At the end of the episode (or upon passing all public tests), the final code is evaluated against **hidden** ground-truth tests to compute a verifiable binary/shaped reward—preventing the model from overfitting to public tests alone.
- **Key Finding:** End-to-end multi-turn RL teaches LLMs to use execution feedback far more effectively than both single-turn RL and inference-time prompting, dramatically shrinking the number of samples needed to solve competitive programming problems [10].
