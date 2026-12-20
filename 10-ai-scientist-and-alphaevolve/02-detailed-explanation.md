# 02 — Detailed Theoretical Explanation

## The AI Scientist Pipeline [21]
1. **Idea Generation:** Given a starter codebase template (e.g., NanoGPT, 2D Diffusion, Grokking), an LLM brainstorms candidate research ideas, scores them on *Interestingness*, *Feasibility*, and *Novelty*, and queries the Semantic Scholar API to filter out already-published ideas.
2. **Experiment Iteration:** A coding agent (Aider) modifies `experiment.py`, executes runs, inspects logs and generated plots, and iteratively refines ablations up to a fixed experiment budget.
3. **Paper Write-up:** Synthesizes experimental tables and figures into a formatted LaTeX manuscript, verifying citations via Semantic Scholar and compiling via `pdflatex`.
4. **Automated Reviewing:** An LLM reviewer calibrated on ICLR review rubrics (using few-shot examples, self-reflection, and ensembling) scores the paper; high-scoring papers feed back into the idea archive for the next open-ended research cycle.

## AlphaEvolve Architecture [22]
Unlike FunSearch (which evolved single short Python functions), AlphaEvolve evolves **entire multi-function files** across any language using four tightly coupled components:
1. **Prompt Sampler:** Selects parent programs and high-performing inspirations from the Program Database, combining them with problem context and previous evaluator metrics.
2. **LLM Ensemble (Throughput + Depth):** Uses a fast model (Gemini 2.0 Flash) for broad, high-throughput exploration and a stronger reasoning model (Gemini 2.0 Pro) for occasional deep conceptual leaps.
3. **Diff-Based Code Mutation:** Models output `<<<<<<< SEARCH ... ======= ... >>>>>>> REPLACE` blocks rather than rewriting whole files, preserving working boilerplate and scaling to hundreds of lines.
4. **Evaluation Cascade & Program Database:** Evaluators run fast unit/correctness checks first and only run expensive benchmarks on passing code. Surviving programs enter an **island-based MAP-Elites** database that balances exploration (diversity across islands) and exploitation (selecting top elites).
