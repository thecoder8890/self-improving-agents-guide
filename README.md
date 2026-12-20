# Stanford CS329A — Self-Improving AI Agents: Independent Study Guide & Engineering Laboratory

**License:** [MIT](LICENSE) | **Python:** `3.10+` | **Status:** [Phase 2 Complete — Core Design & Scaffolding](PROGRESS.md)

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
- [Research Project Index](#research-project-index)
- [Local Environment Setup](#local-environment-setup)
- [Running Jupyter Notebooks & Tests](#running-jupyter-notebooks--tests)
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

1. **Design Inference-Time Scaling Systems:** Compute unbiased `pass@k` curves, implement Best-of-N, self-consistency, and adaptive tree search (LATS, AB-MCTS), and allocate test-time compute optimally against model size.
2. **Engineer Robust Verifiers:** Distinguish Outcome Reward Models (ORMs) from Process Reward Models (PRMs), ensemble weak verifiers (Weaver), and generate step-level annotations automatically (Math-Shepherd).
3. **Ground Agents in Feedback:** Build ReAct tool-using agents, sandboxed execution verifiers (RLEF), and Constitutional AI critique-revision loops.
4. **Master Train-Time RL for Reasoning:** Derive and simulate STaR bootstrapping, PPO, critic-free GRPO (DeepSeekMath), and DAPO (Clip-Higher, dynamic sampling, token-level loss).
5. **Build Open-Ended Self-Improving Loops:** Architect evolutionary agent search (ADAS) and evaluator-guided code evolution pipelines (AI Scientist, AlphaEvolve).
6. **Scale Memory & Long-Horizon Evaluation:** Implement virtual-context memory agents (MemGPT), understand KV-cache self-study (Cartridges) and RAG KV fusion (CacheBlend), and evaluate agents using METR time-horizon, GDPval, and DeepScholar-Bench methodologies.
7. **Ship Production Agentic Systems:** Translate academic paradigms into secure, observable, event-driven enterprise architectures (FastAPI, Spring Boot, Kafka, MCP, Docker/Kubernetes).

---

## Prerequisites

Learners should have familiarity with Python 3.10+, foundational machine learning, and basic probability/optimization (equivalent to Stanford CS224N or CS229S). Self-contained refresher guides are provided in [`00-prerequisites/`](00-prerequisites/):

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

| # | Module Directory | Official Lecture Alignment | Category |
|---|---|---|---|
| 00 | [`00-prerequisites/`](00-prerequisites/) | Foundational Prep | *Independent Supplement* |
| 01 | [`01-agentic-ai-foundations/`](01-agentic-ai-foundations/) | Lecture 1: Course Overview | Official CS329A |
| 02 | [`02-test-time-compute-scaling/`](02-test-time-compute-scaling/) | Lecture 2: Test-Time Compute Scaling | Official CS329A |
| 03 | [`03-verification-and-reward-models/`](03-verification-and-reward-models/) | Lecture 3: Robust Verification | Official CS329A |
| 04 | [`04-tool-use-react-and-rlef/`](04-tool-use-react-and-rlef/) | Lecture 4: Learning from Feedback (Tools/Code) | Official CS329A |
| 05 | [`05-constitutional-ai-and-rlaif/`](05-constitutional-ai-and-rlaif/) | Lecture 4: Constitutional AI & RLAIF | Official CS329A |
| 06 | [`06-multi-step-reasoning-and-planning/`](06-multi-step-reasoning-and-planning/) | Lecture 5: Multi-Step Reasoning / Planning | Official CS329A |
| 07 | [`07-self-training-and-star/`](07-self-training-and-star/) | Lecture 6: Self-Training & STaR | Official CS329A |
| 08 | [`08-train-time-rl-scaling-grpo-dapo/`](08-train-time-rl-scaling-grpo-dapo/) | Lecture 6: Scaling RL (GRPO & DAPO) | Official CS329A |
| 09 | [`09-open-ended-evolution-and-adas/`](09-open-ended-evolution-and-adas/) | Lecture 7: Open-Ended Evolution & ADAS | Official CS329A |
| 10 | [`10-ai-scientist-and-alphaevolve/`](10-ai-scientist-and-alphaevolve/) | Lecture 7: AI Scientist & AlphaEvolve | Official CS329A |
| 11 | [`11-search-and-deep-research-agents/`](11-search-and-deep-research-agents/) | Lecture 8: Search & Deep Research Agents | Official CS329A |
| 12 | [`12-software-engineering-agents/`](12-software-engineering-agents/) | Lecture 13: Agentic Frameworks for SWE | Official CS329A |
| 13 | [`13-agent-memory-and-context/`](13-agent-memory-and-context/) | Lecture 14: Augmenting Agents with Memory | Official CS329A |
| 14 | [`14-agent-evaluation-and-long-horizon/`](14-agent-evaluation-and-long-horizon/) | Lecture 17: Agentic Evaluations & Long-Horizon | Official CS329A |
| 15 | [`15-frontier-reasoning-and-autonomy/`](15-frontier-reasoning-and-autonomy/) | Lectures 9, 15, 16, 18, 19, 20 (Guests & Future) | Official CS329A |
| 16 | [`16-production-engineering-supplement/`](16-production-engineering-supplement/) | Enterprise Systems, MCP, Kafka, Spring Boot, K8s | *Independent Supplement* |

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

All **34 official assigned readings** from Autumn 2025 are verified and cataloged in [REFERENCES.md](REFERENCES.md) and analyzed in [`research-papers/`](research-papers/):

- `research-papers/reading-list.md` — Annotated syllabus-ordered reading guide
- `research-papers/paper-comparison-matrix.md` — 8 structured side-by-side comparison matrices (ReAct vs. Reflexion, RLHF vs. RLAIF, PPO vs. GRPO, GRPO vs. DAPO, PRM vs. ORM, Test-Time vs. Train-Time Scaling, Self-Training vs. RL, AI Scientist vs. AlphaEvolve)
- `research-papers/research-notes/` — Dedicated 22-section reading notes for verified CS329A papers

---

## Practical Implementation Index

All reference implementations in [`implementations/`](implementations/) run completely offline using deterministic mock LLM providers (with pluggable adapters for real APIs):

| Package | Path | Focus |
|---|---|---|
| Basic Agent | `implementations/basic-agent/` | Minimal observe-think-act loop, config, logging, retries |
| ReAct Agent | `implementations/react-agent/` | Tool registry, ReAct parser, sandboxed Python/math execution |
| Verifier Agent | `implementations/verifier-agent/` | Best-of-N, ORM/PRM scoring, weak-verifier ensemble |
| Self-Improving Agent | `implementations/self-improving-agent/` | Iterative reflection + evolutionary code/prompt optimization |
| Memory Agent | `implementations/memory-agent/` | Working/episodic/semantic memory + virtual context paging |
| Multi-Agent System | `implementations/multi-agent-system/` | Planner-Executor-Critic orchestration with message bus |
| Evaluation Framework | `implementations/evaluation-framework/` | `pass@k`, cost-per-solved-task, latency & horizon evaluator |

---

## Research Project Index

Ten independently designed graduate research project proposals—including FinTech, payments fraud detection, and KYC document verification tracks—live in [`research-projects/`](research-projects/), each with literature review, architecture diagram, baselines, metrics, estimated compute cost, and a 4-week execution plan.

---

## Local Environment Setup

```bash
git clone <your-repo-url>
cd Self-improving-agent
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Verify installation:

```bash
ruff check .
pytest -q
```

---

## Running Jupyter Notebooks & Tests

All experiments in [`notebooks/`](notebooks/) use fixed random seeds and synthetic/openly licensed data so they execute cleanly without paid API keys:

```bash
jupyter lab notebooks/
```

To execute all notebooks headlessly (as in CI):

```bash
jupyter nbconvert --to notebook --execute --inplace notebooks/*.ipynb
```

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
