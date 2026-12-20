# Complete Learning Roadmap — Self-Improving AI Agents (CS329A)

This roadmap provides four structured study plans tailored to different schedules and backgrounds, plus a topic dependency graph showing how Stanford CS329A's modules build from inference-time scaling to train-time reinforcement learning, open-ended evolution, memory, evaluation, and production engineering.

---

## Topic Dependency Graph

```mermaid
flowchart TD
    M00["00 Prerequisites<br/>Python, Transformers, RL, Prob/Opt"] --> M01["01 Agentic AI Foundations<br/>(L1 Overview)"]
    M01 --> M02["02 Test-Time Compute Scaling<br/>(L2: Monkeys, Snell, Archon)"]
    M02 --> M03["03 Verification & Reward Models<br/>(L3: ORM, PRM, Math-Shepherd, Weaver)"]
    M03 --> M04["04 Tool Use, ReAct & RLEF<br/>(L4: ReAct, RLEF)"]
    M04 --> M05["05 Constitutional AI & RLAIF<br/>(L4: CAI)"]
    M04 --> M06["06 Multi-Step Reasoning & Planning<br/>(L5: SWiRL, LATS, SPRINT, ADaPT, AB-MCTS)"]
    M03 --> M07["07 Self-Training & STaR<br/>(L6: STaR)"]
    M06 --> M07
    M07 --> M08["08 Train-Time RL Scaling<br/>(L6: DeepSeekMath/GRPO, DAPO)"]
    M06 --> M09["09 Open-Ended Evolution & ADAS<br/>(L7: ADAS)"]
    M08 --> M09
    M09 --> M10["10 AI Scientist & AlphaEvolve<br/>(L7: AI Scientist, AlphaEvolve)"]
    M02 --> M11["11 Search & Deep Research Agents<br/>(L8: AlphaCode, Search-o1)"]
    M04 --> M11
    M11 --> M12["12 Software Engineering Agents<br/>(L13: CodeMonkeys, KernelBench)"]
    M04 --> M13["13 Agent Memory & Context<br/>(L14: MemGPT, Cartridges, CacheBlend)"]
    M06 --> M13
    M10 --> M14["14 Agent Evaluation & Long-Horizon<br/>(L17: METR, GDPval, DeepScholar-Bench)"]
    M12 --> M14
    M13 --> M14
    M14 --> M15["15 Frontier Reasoning & Autonomy<br/>(L9, L15-16, L18-20)"]
    M14 --> M16["16 Production Engineering Supplement<br/>(Independent: FastAPI, Spring Boot, Kafka, MCP)"]
```

---

## Plan Overview

| Roadmap | Duration | Weekly Commitment | Total Hours | Target Audience |
|---|---|---|---|---|
| **Accelerated** | 4 weeks | 15–18 hrs/week | ~65 hrs | Experienced AI/ML engineers shipping LLM systems |
| **Standard** | 8 weeks | 10–12 hrs/week | ~88 hrs | Working software engineers transitioning to Agentic AI |
| **Comprehensive** | 12 weeks | 10–12 hrs/week | ~130 hrs | Graduate students seeking full mathematical & paper mastery |
| **Research-Oriented** | 16 weeks | 12–15 hrs/week | ~210 hrs | AI researchers aiming to publish an original capstone study |

---

## Track 1: Accelerated Roadmap (4 Weeks — Experienced AI Engineers)

**Target:** 2.5 hrs/day Mon–Fri + 3 hrs Saturday (Sunday rest/review).

### Week 1: Inference-Time Scaling, Verification & Tool Feedback (Modules 01–05)
- **Weekly Objectives:** Master `pass@k` scaling, ORM vs. PRM scoring, ReAct/RLEF loops, and Constitutional AI critique-revision.
- **Daily Schedule:**
  - *Mon:* Module 01 + `basic-agent` walkthrough (2.5 hrs)
  - *Tue:* Module 02 + Best-of-N notebook (2.5 hrs)
  - *Wed:* Module 03 + ORM/PRM verifier lab (2.5 hrs)
  - *Thu:* Module 04 + ReAct + code execution feedback (2.5 hrs)
  - *Fri:* Module 05 + Constitutional AI critique loop (2.5 hrs)
  - *Sat:* Read Snell '24, Lightman '23, Yao '22, Gehring '24; complete Module 01–05 self-assessments (3 hrs)
- **Math Concepts:** Unbiased `pass@k`, binary cross-entropy for ORM/PRM, KL-penalized preference objectives.
- **Deliverable:** Runnable Best-of-N + ReAct + Code Verifier pipeline passing all unit tests.
- **Checkpoint:** Explain why majority voting plateaus past ~100 samples without an external verifier and derive `pass@k`.

### Week 2: Multi-Step Planning & Train-Time RL Scaling (Modules 06–08)
- **Weekly Objectives:** Implement tree search (LATS/AB-MCTS), STaR bootstrapping, and GRPO/DAPO advantage computation.
- **Daily Schedule:**
  - *Mon:* Module 06 concepts + SWiRL/ADaPT (2.5 hrs)
  - *Tue:* LATS & AB-MCTS algorithms + tree-search lab (2.5 hrs)
  - *Wed:* Module 07 + STaR notebook (2.5 hrs)
  - *Thu:* Module 08 + PPO vs. GRPO vs. DAPO math (2.5 hrs)
  - *Fri:* GRPO/DAPO advantage simulator + unit tests (2.5 hrs)
  - *Sat:* Read Goldie '25, Zelikman '22, Shao '24, Yu '25; Revision Session #1 (3 hrs)
- **Math Concepts:** UCT/UCB1, Bayesian posterior predictive branching, importance sampling ratios, group-normalized advantages, decoupled clipping (`eps_low`, `eps_high`).
- **Deliverable:** Working GRPO + DAPO advantage & clipping loss implementation with numerical verification.
- **Checkpoint:** Derive why GRPO eliminates the critic network and why DAPO's Clip-Higher prevents entropy collapse.

### Week 3: Evolution, Search, SWE Agents & Memory (Modules 09–13)
- **Weekly Objectives:** Understand ADAS, AI Scientist, AlphaEvolve, Search-o1, CodeMonkeys, KernelBench, MemGPT, Cartridges, and CacheBlend.
- **Daily Schedule:**
  - *Mon:* Module 09 (ADAS) + evolutionary search notebook (2.5 hrs)
  - *Tue:* Module 10 (AI Scientist & AlphaEvolve) + `self-improving-agent` (2.5 hrs)
  - *Wed:* Module 11 (AlphaCode, Search-o1) (2.5 hrs)
  - *Thu:* Module 12 (CodeMonkeys, KernelBench, Agent-System Interfaces) (2.5 hrs)
  - *Fri:* Module 13 (MemGPT, Cartridges, CacheBlend) + `memory-agent` (2.5 hrs)
  - *Sat:* Read Hu '24, Novikov '25, Brown '25, Packer '23; Revision Session #2 (3 hrs)
- **Math Concepts:** MAP-Elites archive selection, `fast_p` kernel speedup metric, KV-cache memory complexity & selective recomputation.
- **Deliverable:** Evolutionary code-optimizer + virtual-memory agent passing integration tests.
- **Checkpoint:** Compare AlphaEvolve's deterministic evaluator loop against AI Scientist's LLM peer reviewer.

### Week 4: Evaluation, Frontier Autonomy, Production & Interview Readiness (Modules 14–16)
- **Weekly Objectives:** Design rigorous agent benchmarks, synthesize frontier guest-lecture themes, and architect production enterprise agents.
- **Daily Schedule:**
  - *Mon:* Module 14 (METR, GDPval, DeepScholar-Bench) + `evaluation-framework` (2.5 hrs)
  - *Tue:* Module 15 (Post-training, AlphaProof, Autonomy, Robotics) + `multi-agent-system` (2.5 hrs)
  - *Wed:* Module 16 (FastAPI, Spring Boot, Kafka, MCP, security/guardrails) (2.5 hrs)
  - *Thu:* Complete 1 mini capstone from `research-projects/` (2.5 hrs)
  - *Fri:* Full interview mock using `interview-preparation/` (2.5 hrs)
  - *Sat:* Final comprehensive revision & benchmark report (3 hrs)
- **Deliverable:** End-to-end evaluated agent system with latency/cost/accuracy dashboard.

---

## Track 2: Standard Roadmap (8 Weeks — Working Software Engineers)

**Target:** 1.5 hrs/day Mon–Fri + 3 hrs Saturday (~10.5 hrs/week).

| Week | Modules | Core Readings | Math Focus | Coding / Lab Deliverable | Checkpoint & Revision |
|---|---|---|---|---|---|
| **Week 1** | `00`, `01` | [S1], [S3], L1 Overview | Probability, softmax, MDPs | Set up env; run `basic-agent` | Prerequisite math quiz |
| **Week 2** | `02`, `03` | Brown '24; Snell '24; Lightman '23; Wang '23 | `pass@k`, ORM/PRM cross-entropy | Best-of-N + `verifier-agent` | Compare ORM vs. PRM trade-offs |
| **Week 3** | `04`, `05` | Yao '22; Gehring '24; Bai '22 | RLHF/RLAIF Bradley-Terry model | `react-agent` + critique-revision | Revision Session #1 (M01–M05) |
| **Week 4** | `06` | Goldie '25; Zhou '23; Prasad '23; Inoue '25 | UCT, recursive decomposition, AB-MCTS | Tree-search & ADaPT lab | Homework Assignment #1 |
| **Week 5** | `07`, `08` | Zelikman '22; Shao '24; Yu '25 | Policy gradient, GRPO, DAPO | STaR & GRPO/DAPO notebooks | Homework Assignment #2 |
| **Week 6** | `09`, `10`, `11` | Hu '24; Lu '24; Novikov '25; Li '25 | MAP-Elites, behavioral clustering | `self-improving-agent` | Revision Session #2 (M06–M11) |
| **Week 7** | `12`, `13`, `14` | Brown '25; Ouyang '25; Packer '23; METR '25 | `fast_p`, KV-cache scaling, time-horizon fit | `memory-agent` + `evaluation-framework` | Homework Assignment #3 |
| **Week 8** | `15`, `16` | Guest syntheses; MCP Spec | Cost/latency Pareto optimization | Production architecture + interview prep | Final Assessment & Capstone Demo |

**Weekly Rhythm (Standard):**
- **Mon–Tue:** Conceptual foundations + Detailed explanation + Architecture diagrams.
- **Wed:** Mathematical foundations (work numerical examples by hand).
- **Thu:** Research paper reading note + comparative analysis.
- **Fri:** Practical Python implementation + Jupyter notebook experiment.
- **Sat:** Practice questions, coding exercises, and weekly spaced revision.

---

## Track 3: Comprehensive Roadmap (12 Weeks — Graduate Students)

**Target:** Matches a full 10-week Stanford quarter + 2 weeks of prerequisites & final project polish (~11 hrs/week).

| Week | Modules | Official Papers Covered | Assignments & Milestones |
|---|---|---|---|
| **Week 1** | `00` Prerequisites | [S1]–[S6] Foundations | Complete all 6 prerequisite guides & math diagnostics |
| **Week 2** | `01`, `02` | Brown '24; Saad-Falcon '24; Snell '24; Schaeffer '25 | Best-of-N & Self-Consistency experiments |
| **Week 3** | `03` | Saad-Falcon '25; Cobbe '21; Lightman '23; Wang '23 | Verifier gap analysis + PRM lab |
| **Week 4** | `04`, `05` | Yao '22; Gehring '24; Bai '22 | **Assignment 1** (Test-time scaling, verification & tool feedback) |
| **Week 5** | `06` | Goldie '25; Zhou '23; SPRINT '25; Prasad '23; Inoue '25 | **Project Proposal** (Select from `research-projects/` or original) |
| **Week 6** | `07`, `08` | Zelikman '22; Shao '24; Yu '25 | STaR + GRPO/DAPO mathematical proofs & simulation |
| **Week 7** | `09`, `10` | Hu '24; Lu '24; Novikov '25 | **Assignment 2** (Multi-step planning, RL & evolution) |
| **Week 8** | `11`, `12` | Li '22; AlphaCode 2 '23; Li '25; Brown '25; Ouyang '25; Wei '24 | **Midterm Project Report** + Revision Session |
| **Week 9** | `13` | Eyuboglu '25; Packer '23; Yao '24 | Memory agent + KV-cache/retrieval benchmark |
| **Week 10** | `14` | METR '25; Patwardhan '25; Patel '25 | **Assignment 3** (SWE, memory & long-horizon evaluation) |
| **Week 11** | `15`, `16` | Guest lecture syntheses & Production Supplement | Enterprise architecture review + interview prep |
| **Week 12** | Capstone | Full paper comparison matrix review | **Final Project Report, Code Release & Poster Summary** |

---

## Track 4: Research-Oriented Roadmap (16 Weeks — AI Researchers)

**Target:** 12–15 hrs/week, combining deep paper reproduction with an original research study.

- **Weeks 1–3 (Inference Scaling & Verification):** Modules `00`–`03`. Reproduce power-law coverage curves (Schaeffer '25) and weak-verifier ensembling (Saad-Falcon '25) on synthetic/open math tasks.
- **Weeks 4–6 (Feedback, Planning & Multi-Step RL):** Modules `04`–`06`. Compare ReAct, ADaPT, LATS, and AB-MCTS under matched token budgets; ablate process vs. outcome filtering (SWiRL).
- **Weeks 7–9 (Train-Time RL & Evolution):** Modules `07`–`10`. Implement and compare STaR, GRPO, and DAPO loss landscapes; build a mini evolutionary code-improvement harness inspired by ADAS and AlphaEvolve.
- **Weeks 10–12 (Specialized Agents, Memory & Evaluation):** Modules `11`–`14`. Evaluate long-horizon decay curves (METR), memory retrieval precision/recall (MemGPT), and automated research synthesis rubrics (DeepScholar-Bench).
- **Weeks 13–16 (Original Research Capstone):** Select one proposal from `research-projects/` (e.g., *Cost-Aware Test-Time Compute Controller* or *Self-Improving Financial Document Verification Agent*). Execute baselines, run ablations, compute statistical significance, write an 8-page workshop-style paper, and publish reproducible code + evaluation scripts.
