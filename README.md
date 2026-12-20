# Stanford CS329A — Self-Improving AI Agents: Independent Study Guide & Engineering Laboratory

**License:** [MIT](LICENSE) | **Python:** `3.10+` | **Status:** [All 7 Phases Complete — 51/51 Tests Passing](PROGRESS.md)

> **Independent Resource Disclaimer:** This repository is an independent educational resource inspired by publicly available materials and research associated with Stanford CS329A. It is not affiliated with, endorsed by, or an official publication of Stanford University or the course instructors. Original course materials and research publications remain the property of their respective copyright holders. See [DISCLAIMER.md](DISCLAIMER.md) for full details.

---

## Table of Contents

- [Overview](#overview)
- [Official Course Information](#official-course-information)
- [Learning Objectives](#learning-objectives)
- [Prerequisites](#prerequisites)
- [Visual Learning Roadmap](#visual-learning-roadmap)
- [Complete Module Navigation](#complete-module-navigation)
- [Study Schedules](#study-schedules)
- [Research Paper Index](#research-paper-index)
- [Practical Implementation Index](#practical-implementation-index)
- [Assessments, Practice & Interview Prep](#assessments-practice--interview-prep)
- [Research Project Index](#research-project-index)
- [Local Environment Setup & Running Tests](#local-environment-setup--running-tests)
- [Automated CI, Quality & Security Workflows](#automated-ci-quality--security-workflows)
- [Contributing & Licensing](#contributing--licensing)
- [References](#references)

---

## Overview

Modern AI systems are transitioning from static, single-shot language models to **self-improving AI agents** that allocate inference-time compute dynamically, verify intermediate reasoning, learn from tool and execution feedback, scale reinforcement learning at training time, evolve their own algorithms, manage long-term memory, and operate reliably over long horizons.

This repository is a **text-first, self-contained graduate study handbook and runnable engineering laboratory** mapped to the verified Autumn 2025 syllabus of Stanford University's **CS329A: Self-Improving AI Agents**. Every explanation, mathematical derivation, Mermaid architecture diagram, Python implementation, notebook, and assessment is **independently authored** so learners can master the material deeply without relying on long video lectures or paid LLM APIs.

---

## Official Course Information

| Attribute | Verified Details |
|---|---|
| **University** | Stanford University |
| **Course Code & Title** | CS329A — Self-Improving AI Agents |
| **Term** | Autumn 2025 (Mon/Fri 4:30–5:50 PM PT, Skilling Auditorium) |
| **Instructors** | Aakanksha Chowdhery and Azalia Mirhoseini |
| **Course Assistants** | Chelsea Zou, Shree Reddy, Kaien Yang, Adrian Gamarra Lafuente |
| **Format & Units** | Graduate Seminar (3 units) |
| **Coursework** | 3 Homework Assignments (50%) + Team Research Project (50%) |
| **Official Website** | https://cs329a.stanford.edu/ |
| **Official Video Playlist** | https://www.youtube.com/playlist?list=PLangBM27OtEA (9 published core lectures) |

See [COURSE_COVERAGE.md](COURSE_COVERAGE.md) for the full 20-lecture mapping, YouTube alignment, and transparent separation between official CS329A topics and supplementary engineering extensions.

---

## Learning Objectives

By completing this repository, you will be able to:

1. **Design Inference-Time Scaling Systems:** Compute unbiased `pass@k` curves, implement Best-of-N, self-consistency, and adaptive tree search (LATS, ADaPT, AB-MCTS), and allocate test-time compute optimally against model size.
2. **Engineer Robust Verifiers:** Distinguish Outcome Reward Models (ORMs) from Process Reward Models (PRMs), ensemble weak verifiers (Weaver), and generate step-level annotations automatically (Math-Shepherd).
3. **Ground Agents in Feedback:** Build ReAct tool-using agents, sandboxed execution verifiers (RLEF with environment-token loss masking), and Constitutional AI critique-revision loops.
4. **Master Train-Time RL for Reasoning:** Derive and simulate STaR bootstrapping, PPO, critic-free GRPO (DeepSeekMath), and DAPO (Clip-Higher, Dynamic Sampling, Token-Level Loss, Overlong Reward Shaping).
5. **Build Open-Ended Self-Improving Loops:** Architect evolutionary agent search (ADAS / MAP-Elites) and evaluator-guided code evolution pipelines (The AI Scientist, AlphaEvolve).
6. **Scale Memory & Long-Horizon Evaluation:** Implement virtual-context memory agents (MemGPT), understand KV-cache self-study (Cartridges) and RAG KV fusion (CacheBlend), and evaluate agents using METR time-horizon ($H_{50}/H_{80}$), `pass^k`, CPST, GDPval, and DeepScholar-Bench methodologies.
7. **Ship Production Agentic Systems:** Translate academic paradigms into secure, observable, event-driven enterprise architectures (FastAPI, Java Spring Boot, Kafka, MCP, Redis, OpenTelemetry, HITL gates).

---

## Prerequisites

Learners should have familiarity with Python 3.10+, foundational machine learning, and basic probability/optimization (equivalent to Stanford CS224N or CS229S). Self-contained refresher guides are provided in [`00-prerequisites/`](00-prerequisites/README.md):

- `python-for-ai.md` — Modern Python typing, dataclasses, async orchestration, structured logging
- `transformer-foundations.md` — Scaled dot-product attention, KV caching, autoregressive decoding
- `llm-fundamentals.md` — Pre-training, SFT, tokenization, temperature/top-p sampling
- `reinforcement-learning.md` — MDPs, policy gradients, advantage estimation, PPO
- `probability-and-optimization.md` — Expectations, KL divergence, cross-entropy, importance sampling
- `llm-api-fundamentals.md` — Tool/function calling schemas, retries, deterministic mock harnesses

---

## Visual Learning Roadmap

```mermaid
flowchart LR
    P["00 Prerequisites"] --> F["01 Foundations"]
    F --> TTC["02–03 Test-Time Compute<br/>& Verification"]
    TTC --> FB["04–06 Tools, CAI &<br/>Multi-Step Planning"]
    FB --> RL["07–08 STaR, GRPO<br/>& DAPO RL Scaling"]
    RL --> EVO["09–10 Open-Ended Evolution<br/>ADAS, AI Scientist, AlphaEvolve"]
    EVO --> SPEC["11–13 Search, SWE<br/>& Agent Memory"]
    SPEC --> EVAL["14–15 Long-Horizon Eval<br/>& Frontier Autonomy"]
    EVAL --> PROD["16 Production Engineering<br/>Supplement"]
```

---

## Complete Module Navigation

Every module (`01`–`16`) contains 14 standardized Markdown guides (`README.md`, `01-conceptual-foundations.md` through `12-summary-and-cheatsheet.md`, `references.md`), a runnable offline Python lab (`examples/`), and deterministic unit tests (`tests/`).

| # | Module Directory | Official Lecture Alignment | Category |
|---|---|---|---|
| 00 | [`00-prerequisites/`](00-prerequisites/README.md) | Foundational Prep | *Independent Supplement* |
| 01 | [`01-agentic-ai-foundations/`](01-agentic-ai-foundations/README.md) | Lecture 1: Course Overview | Official CS329A |
| 02 | [`02-test-time-compute-scaling/`](02-test-time-compute-scaling/README.md) | Lecture 2: Test-Time Compute Scaling | Official CS329A |
| 03 | [`03-verification-and-reward-models/`](03-verification-and-reward-models/README.md) | Lecture 3: Robust Verification | Official CS329A |
| 04 | [`04-tool-use-react-and-rlef/`](04-tool-use-react-and-rlef/README.md) | Lecture 4: Learning from Feedback (Tools/Code) | Official CS329A |
| 05 | [`05-constitutional-ai-and-rlaif/`](05-constitutional-ai-and-rlaif/README.md) | Lecture 4: Constitutional AI & RLAIF | Official CS329A |
| 06 | [`06-multi-step-reasoning-and-planning/`](06-multi-step-reasoning-and-planning/README.md) | Lecture 5: Multi-Step Reasoning / Planning | Official CS329A |
| 07 | [`07-self-training-and-star/`](07-self-training-and-star/README.md) | Lecture 6: Self-Training & STaR | Official CS329A |
| 08 | [`08-train-time-rl-scaling-grpo-dapo/`](08-train-time-rl-scaling-grpo-dapo/README.md) | Lecture 6: Scaling RL (GRPO & DAPO) | Official CS329A |
| 09 | [`09-open-ended-evolution-and-adas/`](09-open-ended-evolution-and-adas/README.md) | Lecture 7: Open-Ended Evolution & ADAS | Official CS329A |
| 10 | [`10-ai-scientist-and-alphaevolve/`](10-ai-scientist-and-alphaevolve/README.md) | Lecture 7: AI Scientist & AlphaEvolve | Official CS329A |
| 11 | [`11-search-and-deep-research-agents/`](11-search-and-deep-research-agents/README.md) | Lecture 8: Search & Deep Research Agents | Official CS329A |
| 12 | [`12-software-engineering-agents/`](12-software-engineering-agents/README.md) | Lecture 13: Agentic Frameworks for SWE | Official CS329A |
| 13 | [`13-agent-memory-and-context/`](13-agent-memory-and-context/README.md) | Lecture 14: Augmenting Agents with Memory | Official CS329A |
| 14 | [`14-agent-evaluation-and-long-horizon/`](14-agent-evaluation-and-long-horizon/README.md) | Lecture 17: Agentic Evaluations & Long-Horizon | Official CS329A |
| 15 | [`15-frontier-reasoning-and-autonomy/`](15-frontier-reasoning-and-autonomy/README.md) | Lectures 9, 15, 16, 18, 19, 20 (Guests & Future) | Official CS329A |
| 16 | [`16-production-engineering-supplement/`](16-production-engineering-supplement/README.md) | Enterprise Systems, MCP, Kafka, Spring Boot, K8s | *Independent Supplement* |

---

## Study Schedules

Choose a track in [ROADMAP.md](ROADMAP.md):

| Track | Duration | Weekly Effort | Best For |
|---|---|---|---|
| **Accelerated** | 4 weeks | 15–18 hrs/wk | Experienced AI engineers |
| **Standard** | 8 weeks | 10–12 hrs/wk | Working software engineers |
| **Comprehensive** | 12 weeks | 10–12 hrs/wk | Graduate students |
| **Research-Oriented** | 16 weeks | 12–15 hrs/wk | AI researchers & capstone builders |

---

## Research Paper Index

All **34 official assigned readings** from Autumn 2025 are verified and cataloged in [REFERENCES.md](REFERENCES.md) and analyzed in [`research-papers/`](research-papers/reading-list.md):

- [`research-papers/reading-list.md`](research-papers/reading-list.md) — Verified 34-paper syllabus-ordered reading list
- [`research-papers/paper-comparison-matrix.md`](research-papers/paper-comparison-matrix.md) — 8 side-by-side comparison matrices (Test-Time Scaling, Verifiers, Feedback/CAI, Planning, RL Scaling, Open-Ended Evolution, Memory Systems, Long-Horizon Benchmarks)
- `research-papers/research-notes/` — Dedicated structured reading notes across core CS329A paper clusters

---

## Practical Implementation Index

All 7 reference packages in `implementations/` and 4 executable notebooks in `notebooks/` run **100% offline** using deterministic mock LLM providers:

| Package | Path | Focus |
|---|---|---|
| Basic Agent | [`implementations/basic-agent/`](implementations/basic-agent/README.md) | Minimal observe-think-act loop, `ModelBackend` protocol, step caps |
| ReAct Agent | [`implementations/react-agent/`](implementations/react-agent/README.md) | Structured ReAct loop, tool registry, multi-turn error recovery |
| Verifier Agent | [`implementations/verifier-agent/`](implementations/verifier-agent/README.md) | Unbiased `pass@k`, Majority Vote, Best-of-N PRM, Weaver ensembling |
| Self-Improving Agent | [`implementations/self-improving-agent/`](implementations/self-improving-agent/README.md) | GRPO group advantages, DAPO Dynamic Sampling & Clip-Higher |
| Memory Agent | [`implementations/memory-agent/`](implementations/memory-agent/README.md) | MemGPT working/FIFO/recall paging + episodic/semantic/procedural store |
| Multi-Agent System | [`implementations/multi-agent-system/`](implementations/multi-agent-system/README.md) | Role-separated Planner-Worker-Critic orchestration with revision rounds |
| Evaluation Framework | [`implementations/evaluation-framework/`](implementations/evaluation-framework/README.md) | `pass@1`, `pass^k`, Cost Per Solved Task (CPST), and P95 latency harness |

---

## Assessments, Practice & Interview Prep

- **Independent Homeworks (`HW1`–`HW3`):** [`assignments/README.md`](assignments/README.md) with separated reference solutions in `assignments/solutions/`.
- **Practice Questions:** Dedicated `10-practice-questions.md` in every module with separated worked solutions in [`practice-questions/README.md`](practice-questions/README.md).
- **Interview Preparation:** [`interview-preparation/README.md`](interview-preparation/README.md) covering ML/RL theory, 5 agentic system design case studies, and timed coding/debugging drills.

---

## Research Project Index

Ten independently designed graduate research project proposals—including **3 industry-grounded proposals in FinTech, Payments Reconciliation, Fraud Detection, and Multimodal KYC Verification**—live in [`research-projects/README.md`](research-projects/README.md).

---

## Local Environment Setup & Running Tests

All 51 unit tests and 16 module labs run with **Python 3.10+ standard library only** (zero paid API keys required):

```bash
git clone <your-repo-url>
cd Self-improving-agent

# Run root implementation tests (7 tests)
python3 -m unittest discover -s tests -v

# Run all 16 module test suites (44 tests)
for dir in [0-1][0-9]-*/tests; do
  python3 -m unittest discover -s "$dir" -v
done
```

Optional virtual environment for Jupyter notebooks and linting:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
jupyter lab notebooks/
```

---

## Automated CI, Quality & Security Workflows

This repository includes automated GitHub Actions workflows and dependency maintenance under `.github/`:

| Workflow | File | Purpose |
|---|---|---|
| **Core CI** | [`.github/workflows/ci.yml`](.github/workflows/ci.yml) | Runs all 51 unit tests, executes all 16 module labs, and verifies all 4 Jupyter notebooks offline |
| **Link Check** | [`.github/workflows/link-check.yml`](.github/workflows/link-check.yml) | Validates Markdown links via `lychee` on pushes, PRs, and weekly Mondays (08:00 UTC) |
| **Python Lint** | [`.github/workflows/lint.yml`](.github/workflows/lint.yml) | Runs Ruff linting across `implementations/`, `tests/`, and module code |
| **Docs Quality** | [`.github/workflows/docs-check.yml`](.github/workflows/docs-check.yml) | Checks LaTeX delimiters, Mermaid/code fences, relative links, and `DISCLAIMER.md` |
| **Secret Scan** | [`.github/workflows/secret-scan.yml`](.github/workflows/secret-scan.yml) | Scans commits and PRs with Gitleaks to prevent accidental API key leaks |
| **Dependabot** | [`.github/dependabot.yml`](.github/dependabot.yml) | Weekly automated dependency updates for GitHub Actions and Python packages |

---

## Contributing & Licensing

- **Contributing:** Read [CONTRIBUTING.md](CONTRIBUTING.md) and [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).
- **Citation:** Use [CITATION.cff](CITATION.cff) to cite original materials from this repository.
- **License:** Original educational text, diagrams, notebooks, and code are licensed under the [MIT License](LICENSE). Third-party papers and official Stanford materials remain the property of their respective copyright holders.

---

## References

- Consolidated Bibliography: [REFERENCES.md](REFERENCES.md)
- Technical Glossary: [GLOSSARY.md](GLOSSARY.md)
- Course Coverage Matrix: [COURSE_COVERAGE.md](COURSE_COVERAGE.md)
- Development Tracker: [PROGRESS.md](PROGRESS.md)
