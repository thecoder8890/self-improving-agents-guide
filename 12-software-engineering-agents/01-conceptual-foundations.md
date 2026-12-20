# 01 — Conceptual Foundations: Software Engineering Agents

## Beginner-Friendly Introduction
Software engineering is the flagship proving ground for self-improving agents because codebases have **grounded, executable feedback**: compilers, linters, unit tests, and hardware profilers. Unlike single-function coding puzzles, real SWE tasks (like SWE-bench issues or GPU kernel optimization) require navigating multi-file repositories, reproducing bugs, writing regression tests, editing code iteratively, and choosing the right patch when multiple candidate fixes exist.

Three complementary pillars define modern SWE agents:
1. **Scaling Serial + Parallel Test-Time Compute (CodeMonkeys [26]):** Run multiple independent agent trajectories in parallel, where each trajectory iteratively edits code *and* writes reproduction tests, then cross-evaluate all candidate patches against all generated tests to pick the winning fix.
2. **Performance-Aware Hardware Synthesis (KernelBench [27]):** Correctness alone isn't enough for systems code—an LLM-generated CUDA/Triton kernel must be both **correct** and **faster than PyTorch Eager/Compile** by a threshold $p$ (`fast_p`).
3. **Clean Agent-System Interfaces (Wei et al. [28]):** The design of the interface between an LLM and the software environment (file views, diff tools, concise error feedback) often matters as much as the base model itself.
