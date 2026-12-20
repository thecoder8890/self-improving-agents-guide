# 06 — Research Paper Analysis

## Primary Paper: Automated Design of Agentic Systems (ADAS) [20]
- **Authors:** Shengran Hu, Cong Lu, Jeff Clune (University of British Columbia, Vector Institute, Canada CIFAR AI Chair)
- **Venue & Date:** arXiv Aug 2024; ICLR 2025 (`https://arxiv.org/abs/2408.08435`)
- **Core Thesis:** Rather than hand-engineering agentic workflows, we should formulate agent design as a search problem over Turing-complete code and let an LLM Meta Agent invent new architectures iteratively from an archive.

### Key Contributions
1. **Formalization of ADAS:** Defines three pillars—Search Space (Python code), Search Algorithm (Meta Agent Search), and Evaluation Function (validation benchmark).
2. **Meta Agent Search:** Uses a growing archive of discovered agent implementations and their scores to condition an LLM researcher to propose novel, working Python `forward()` functions.
3. **Strong Empirical Gains & Cross-Domain Transfer:** Evaluated across ARC, Reading Comprehension (DROP), Math (MGSM), Science (GPQA), and Reasoning (MMLU). Discovered architectures (such as dynamic specialist ensembles and multi-stage refine-and-vote workflows) substantially outperform hand-designed baselines (CoT, Self-Consistency, Debate, Reflexion) and transfer across both domains and foundation models.

### Limitations Noted by Authors & Critics
- **Single-file Python scope:** Candidates operate within a fixed `forward(taskInfo)` wrapper rather than modifying repository-scale infrastructure or training weights.
- **Cost-unaware fitness:** Early ADAS optimizes accuracy without explicitly penalizing token/call budget, sometimes discovering expensive multi-call ensembles.
- **Safety of executing LLM-generated code:** Requires strict OS/container sandboxing to prevent arbitrary filesystem or network side effects.
