# 01 — Conceptual Foundations: Open-Ended Evolution & ADAS

## Beginner-Friendly Introduction
Earlier modules improved an agent in two ways: spending more **test-time compute** on a fixed reasoning workflow (Modules 02–06) or updating the LLM's **weights** via STaR/GRPO/DAPO (Modules 07–08). Notice what stayed frozen in both paradigms: the **agentic scaffolding**—the Python control flow that decides how many LLM calls to make, which prompts to pass, how to critique outputs, and how to aggregate votes.

Researchers hand-designed famous scaffolds like Chain-of-Thought, Self-Consistency, Multi-Agent Debate, and Reflexion. **Automated Design of Agentic Systems (ADAS)** [20] flips the script: instead of humans manually inventing the next agent architecture, a **Meta Agent** writes new agent programs in Python, executes them on a validation suite, records their code and scores in a growing **Archive**, and iteratively invents better architectures conditioned on everything discovered so far.

## Key Terminology
- **Agentic System / Scaffold:** A Python program (defining prompts, loops, branching, tool calls, and aggregation logic) that wraps one or more frozen foundation model calls.
- **Meta Agent:** A frontier LLM prompted to act as an AI researcher that reads an archive of prior agent implementations and proposes novel Python agent code.
- **Archive:** A persistent log of previously discovered agent programs, their natural-language rationales, and their empirical benchmark scores.
- **Open-Ended Evolution (OEE):** A search process that continually produces novel, increasingly capable artifacts without converging prematurely to a single static optimum.
- **Quality-Diversity (QD) / MAP-Elites:** An evolutionary framework that partitions the search space into behavioral niches (cells) and retains the highest-fitness solution in *each* niche rather than keeping only the single global best.

## Why Search Over Code Instead of Prompts Alone?
Prompt optimization (e.g., DSPy or APE) tunes text strings inside a fixed graph. Searching over **Turing-complete Python code** allows the Meta Agent to invent entirely new control structures: dynamic routing, multi-persona specialist panels, iterative feedback loops, and custom voting rules—strictly subsuming prompt optimization.
