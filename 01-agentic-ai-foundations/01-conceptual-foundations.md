# 01 — Conceptual Foundations: From Chatbots to Self-Improving Agents

## 1. Plain-Language Intuition

If you ask a standard LLM chatbot *"Fix the failing unit test in my repository"*, it guesses a patch in a single forward pass—without running the test suite, reading stack traces, or verifying whether its code even compiles. That is **open-loop generation**: the model produces output and never sees the consequences.

An **AI Agent** closes the loop. It perceives an environment (files, APIs, shell outputs, test suites), reasons about what to do next, takes an action, observes the grounded result, and adapts its next step accordingly. A **Self-Improving AI Agent** goes one step further: it systematically converts feedback from verifiers, compilers, environments, or itself into **higher capability**—either within the current problem (test-time compute), across future tasks (memory), or permanently into its weights and code (train-time RL and evolution).

## 2. Key Terminology Defined First

- **Environment:** Everything external to the LLM that responds to actions (e.g., a Python interpreter, a Git repository, a search engine, a SQL database, or a simulated robot).
- **Observation:** Grounded feedback returned by the environment after an action (e.g., `stdout`, `stderr`, HTTP status, verifier score).
- **Trajectory ($\tau$):** The full chronological sequence of states, thoughts, actions, and observations from task start to termination.
- **Verifier:** Any deterministic program (compiler, unit test, formal proof checker) or learned model (ORM/PRM/LLM-judge) that evaluates candidate outputs.
- **Autonomy:** The degree to which the system controls its own control flow, tool selection, planning horizon, and stopping condition.

## 3. Chatbot vs. Workflow vs. Autonomous Agent

| Dimension | Chatbot | Agentic Workflow | Autonomous Self-Improving Agent |
|---|---|---|---|
| **Control Flow** | Single-turn or human-driven chat | Pre-authored DAG / state machine | Dynamic, model-driven planning & replanning |
| **Environment Grounding** | None (parametric memory only) | Fixed tool calls at predefined nodes | Adaptive tool selection, execution & error recovery |
| **Verification** | User manually checks output | Static assertions or schema checks | Active verifiers, search, reflection, or RL updates |
| **Failure Recovery** | User must re-prompt | Explicit hardcoded retry branches | Diagnoses trace, revises hypothesis, tries new strategy |
| **Best Use Case** | Drafting, Q&A, summarization | Predictable business pipelines | Software engineering, math/STEM research, open-ended tasks |

## 4. The Three Axes of Self-Improvement

Stanford CS329A organizes self-improvement around a unified question: **Where does the feedback go?**

1. **Within-Task Self-Improvement (Test-Time Compute):** Spend more inference compute on the current prompt via repeated sampling, verification, tree search, and iterative refinement (Modules 02–06). Weights stay frozen.
2. **Across-Task Self-Improvement (Memory & Context):** Persist lessons, failed trajectories, facts, and reusable procedures across episodes without retraining weights (Module 13).
3. **Across-Generation Self-Improvement (Train-Time RL & Evolution):** Use verified trajectories, AI feedback, or evolutionary evaluators to permanently update model weights (STaR, RLEF, GRPO, DAPO) or the agent's own source code (ADAS, AI Scientist, AlphaEvolve) (Modules 05, 07–10).
