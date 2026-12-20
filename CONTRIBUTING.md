# Contributing Guidelines

Thank you for your interest in improving this independent study guide for **Self-Improving AI Agents** (inspired by Stanford CS329A, Autumn 2025).

## Core Principles

1. **Originality & Copyright Compliance:** All contributions—explanations, diagrams, code, notebooks, and exercises—must be independently written. Never submit lecture transcripts, copied slides, verbatim passages from papers, or restricted Stanford homework prompts/solutions.
2. **Citation & Grounding Accuracy:** Every research-specific claim, benchmark figure, or algorithmic detail must cite its verified official paper or technical report using our standard reference format in `REFERENCES.md`. Clearly separate author-reported results from independent analysis.
3. **Reproducibility:** All Python modules and Jupyter notebooks must run offline using deterministic seeds and mock/local LLM backends without requiring paid API keys.

## Workflow

1. Fork the repository and create a descriptive feature branch (`git checkout -b feat/module-02-math`).
2. Follow the standard module structure (13 Markdown files + `examples/`, `notebooks/`, `tests/`).
3. Run quality checks before opening a pull request:
   ```bash
   ruff check .
   pytest -q
   ```
4. Ensure all GitHub-compatible LaTeX equations (`$...$`, `$$...$$`) and Mermaid diagrams render cleanly.
5. Update `PROGRESS.md` and `COURSE_COVERAGE.md` when completing or revising modules.

## Commit Message Style

Use clear, scoped commits:
- `docs(module-02): add mathematical foundations and numerical examples`
- `feat(implementations): add deterministic ReAct agent with code verifier`
- `test(grpo): add unit tests for group-relative advantage normalization`
