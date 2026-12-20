# Course Coverage Matrix — Stanford CS329A (Autumn 2025)

This document maps the verified official Stanford University **CS329A: Self-Improving AI Agents** (Autumn 2025) syllabus (`https://cs329a.stanford.edu/`) and Stanford Online YouTube playlist (`https://www.youtube.com/playlist?list=PLangBM27OtEA`) onto this repository's modules, labs, and assessments.

> **Transparency Note:** Official Stanford CS329A topics are strictly separated from independently developed supplementary modules (`00-prerequisites` and `16-production-engineering-supplement`). Minor discrepancies observed on the official course page (e.g., Homework 2 due date listed as Oct 22 in the Schedule table vs. Oct 23 in the Grading section) are documented honestly rather than smoothed over.

---

## Verified Official Lecture-to-Video Mapping

| Official # | Date (2025) | Official Title | Public YouTube Part | Duration | Mapped Repo Module |
|---|---|---|---|---|---|
| 1 | Mon Sep 22 | Course Overview | Part 1 | 1:09:42 | `01-agentic-ai-foundations` |
| 2 | Fri Sep 26 | Test-time Compute Scaling | Part 2 | 1:03:21 | `02-test-time-compute-scaling` |
| 3 | Mon Sep 29 | Robust Verification | Part 3 | 1:12:59 | `03-verification-and-reward-models` |
| 4 | Fri Oct 3 | Learning from feedback with tools/code | Part 4 | 1:11:13 | `04-tool-use-react-and-rlef` & `05-constitutional-ai-and-rlaif` |
| 5 | Mon Oct 6 | Multi-step Reasoning/Planning | Part 5 | 1:14:56 | `06-multi-step-reasoning-and-planning` |
| 6 | Fri Oct 10 | Train Time Scaling/Scaling RL | Part 6 | 1:12:39 | `07-self-training-and-star` & `08-train-time-rl-scaling-grpo-dapo` |
| 7 | Mon Oct 13 | Open-Ended Evolution of Self-Improving Agents | Not published | — | `09-open-ended-evolution-and-adas` & `10-ai-scientist-and-alphaevolve` |
| 8 | Fri Oct 17 | Self improvement with Search & Deep Research Agents | Part 7 | 1:12:27 | `11-search-and-deep-research-agents` |
| 9 | Mon Oct 20 | Guest: Melvin Johnson (Google DeepMind) — Evolution of Post-training from Chatbots to Agents | Not published | — | `15-frontier-reasoning-and-autonomy` |
| 10–12 | Oct 24–31 | Midterm Presentations | — | — | `research-projects/` |
| 13 | Mon Nov 3 | Agentic Frameworks for Software Engineering | Not published | — | `12-software-engineering-agents` |
| 14 | Fri Nov 7 | Augmenting Agents with Memory (Guest: Junchen Jiang, LMCache / UChicago) | Not published | — | `13-agent-memory-and-context` |
| 15 | Mon Nov 10 | Guest: Denny Zhou (Google DeepMind) — LLM Reasoning | Not published | — | `15-frontier-reasoning-and-autonomy` |
| 16 | Fri Nov 14 | Guest: Thang Luong (Google DeepMind) — Towards AI Superhuman Reasoning: AlphaProof, AlphaGeometry & Gemini IMO Gold Medal | Not published | — | `15-frontier-reasoning-and-autonomy` |
| 17 | Mon Nov 17 | Agentic Evaluations & Long-Horizon Tasks | Part 8 | 1:15:18 | `14-agent-evaluation-and-long-horizon` |
| 18 | Fri Nov 21 | Guest: Misha Laskin (Reflection AI) — Building Agentic Systems for Autonomy | Not published | — | `15-frontier-reasoning-and-autonomy` |
| 19 | Mon Dec 1 | Guest: Danny Driess (Physical Intelligence) — Multimodal AI Agents in Robotics | Not published | — | `15-frontier-reasoning-and-autonomy` |
| 20 | Fri Dec 5 | Future Research Areas | Part 9 | 1:07:42 | `15-frontier-reasoning-and-autonomy` |

---

## Master Course Coverage Matrix

| Module | Official Lecture | Core Concepts | Required Readings | Practical Lab | Prerequisites | Status |
|---|---|---|---|---|---|---|
| `00-prerequisites` | *Independent Supplement* | Python typing/async, Transformer self-attention, LLM decoding, MDP/RL basics, KL divergence & optimization, LLM API patterns | [S1] Vaswani '17; [S2] Schulman '17; [S3] Wei '22 | Mock LLM client & deterministic harness | Basic Python & ML | Scaffolded |
| `01-agentic-ai-foundations` | L1: Course Overview | Agent vs. chatbot vs. workflow, perception-reasoning-action-observation loop, three axes of self-improvement (inference, memory, training), HITL | — (L1 Overview) | `implementations/basic-agent/` | `00-prerequisites` | Scaffolded |
| `02-test-time-compute-scaling` | L2: Test-time Compute Scaling | Repeated sampling, coverage vs. precision, unbiased `pass@k`, inference scaling power laws, Best-of-N, beam/tree search, Archon architecture search, compute-optimal allocation | [1] Brown '24; [2] Saad-Falcon '24; [3] Snell '24; [4] Schaeffer '25 | Best-of-N & self-consistency benchmark | `01` | Scaffolded |
| `03-verification-and-reward-models` | L3: Robust Verification | Generation-verification gap, Outcome Reward Models (ORM) vs. Process Reward Models (PRM), weak verifier ensembling (Weaver), automatic Monte Carlo process annotation (Math-Shepherd), reward hacking | [5] Saad-Falcon '25; [6] Cobbe '21; [7] Lightman '23; [8] Wang '23 | `implementations/verifier-agent/` | `02` | Scaffolded |
| `04-tool-use-react-and-rlef` | L4: Learning from Feedback with Tools/Code | ReAct thought-action-observation traces, function calling, sandboxed code execution, multi-turn execution feedback, Reinforcement Learning from Execution Feedback (RLEF) | [9] Yao '22; [10] Gehring '24 | `implementations/react-agent/` | `03` | Scaffolded |
| `05-constitutional-ai-and-rlaif` | L4: Learning from Feedback with Tools/Code | Constitutional principles, SL-CAI critique-and-revision bootstrapping, RL-CAI / RLAIF preference modeling, RLHF vs. RLAIF trade-offs, harmlessness-helpfulness Pareto frontier | [11] Bai '22 | Critique-revision pipeline | `04` | Scaffolded |
| `06-multi-step-reasoning-and-planning` | L5: Multi-step Reasoning/Planning | Step-wise RL with synthetic trajectories (SWiRL), process vs. outcome filtering, Language Agent Tree Search (LATS/MCTS), interleaved parallel planning (SPRINT), recursive as-needed decomposition (ADaPT), adaptive width-vs-depth tree search (AB-MCTS) | [12] Goldie '25; [13] Zhou '23; [14] SPRINT '25; [15] Prasad '23; [16] Inoue '25 | Tree-search & adaptive decomposition lab | `04` | Scaffolded |
| `07-self-training-and-star` | L6: Train Time Scaling/Scaling RL | Self-Taught Reasoner (STaR), rejection sampling fine-tuning, rationalization from ground-truth hints, iterative self-bootstrapping, data diversity & collapse risks | [17] Zelikman '22 | STaR synthetic bootstrapping notebook | `03`, `06` | Scaffolded |
| `08-train-time-rl-scaling-grpo-dapo` | L6: Train Time Scaling/Scaling RL | Policy gradients, PPO vs. critic-free GRPO, group-relative advantage normalization, KL regularization, DAPO (Clip-Higher, Dynamic Sampling, Token-Level Policy Gradient Loss, Overlong Reward Shaping), entropy collapse prevention | [18] Shao '24; [19] Yu '25 | GRPO & DAPO advantage simulator | `07` | Scaffolded |
| `09-open-ended-evolution-and-adas` | L7: Open-Ended Evolution | Evolutionary search over code/workflows, Meta Agent Search (ADAS), archive-conditioned mutation, novelty reflection, quality-diversity (MAP-Elites) | [20] Hu, Lu & Clune '24 | Evolutionary workflow search lab | `06`, `08` | Scaffolded |
| `10-ai-scientist-and-alphaevolve` | L7: Open-Ended Evolution | Automated end-to-end scientific discovery (The AI Scientist), automated LLM peer review, asynchronous LLM-driven code mutation + deterministic evaluators (AlphaEvolve), island-based MAP-Elites | [21] Lu '24; [22] Novikov '25 | `implementations/self-improving-agent/` | `09` | Scaffolded |
| `11-search-and-deep-research-agents` | L8: Self-Improvement with Search & Deep Research Agents | Massive sampling + behavioral clustering (AlphaCode / AlphaCode 2), agentic search-in-the-loop reasoning (Search-o1), Reason-in-Documents retrieval synthesis | [23] Li '22; [24] DeepMind '23; [25] Li '25 | Iterative search-augmented reasoning lab | `02`, `04` | Scaffolded |
| `12-software-engineering-agents` | L13: Agentic Frameworks for Software Engineering | Serial vs. parallel test-time compute for SWE-bench (CodeMonkeys), top-k generated test filtering, GPU kernel synthesis & `fast_p` metric (KernelBench), Agent-System Interfaces & AutoGuide feedback (Wei et al.) | [26] Ehrlich/Brown '25; [27] Ouyang '25; [28] Wei '24 | Multi-candidate patch + test selection lab | `04`, `11` | Scaffolded |
| `13-agent-memory-and-context` | L14: Augmenting Agents with Memory | Short-term, episodic, semantic & procedural memory, OS-style virtual context paging (MemGPT), self-study KV-cache compression (Cartridges), selective KV recomputation for RAG (CacheBlend) | [29] Eyuboglu '25; [30] Packer '23; [31] Yao '24 | `implementations/memory-agent/` | `04`, `06` | Scaffolded |
| `14-agent-evaluation-and-long-horizon` | L17: Agentic Evaluations & Long-Horizon Tasks | Task success rate, `pass@k`, cost per solved task, latency, METR exponential task-horizon scaling, real-world economic deliverables (GDPval), live research synthesis evaluation (DeepScholar-Bench), benchmark contamination | [32] METR '25; [33] Patwardhan '25; [34] Patel '25 | `implementations/evaluation-framework/` | `02`–`13` | Scaffolded |
| `15-frontier-reasoning-and-autonomy` | L9, L15, L16, L18, L19, L20 | Post-training chatbots to agents, LLM reasoning principles, formal theorem proving (AlphaProof/AlphaGeometry), autonomous agent engineering, multimodal robotics, open research frontiers | Guest Lectures & L20 Synthesis | `implementations/multi-agent-system/` | `08`, `14` | Scaffolded |
| `16-production-engineering-supplement` | *Independent Supplement* | Agent orchestration, FastAPI & Java Spring Boot integration, Kafka event-driven workflows, Model Context Protocol (MCP), Docker/K8s, Redis/vector stores, observability, LangGraph, prompt-injection defense, tool authorization, HITL approval, cost/latency budgets | [S8] MCP Spec & Engineering References | Production architecture templates | `12`–`14` | Scaffolded |
