# CS329A Research Paper Comparison Matrices (8 Dimensions)

## Matrix 1: Test-Time Compute Scaling (L2)
| Method / Paper | Mechanism | Verifier Required? | Compute Axis | Best Use Case |
|---|---|---|---|---|
| **Repeated Sampling [1]** | Sample $N$ independent solutions | Yes (for selection) | Parallel width | High coverage (`pass@k`) on math/code |
| **Snell et al. [3]** | Adaptive Best-of-N vs. Beam vs. Revision | PRM / Verifier | Compute-optimal routing | Matching compute to problem difficulty |
| **Archon [2]** | Architecture search over inference components | Optional (LM judges) | Compound inference graphs | Multi-model ensembles & reranking |
| **Power-Law Analysis [4]** | Theoretical distribution of per-problem $p_i$ | N/A (theory) | Scaling law analysis | Predicting returns from extra samples |

## Matrix 2: Verification & Reward Models (L3)
| Method / Paper | Granularity | Supervision Source | Strengths | Failure Mode |
|---|---|---|---|---|
| **ORM [6]** | Final answer | Final-answer correctness | Cheap to label | Misses lucky wrong reasoning |
| **PRM800K [7]** | Per-step | Human step annotations | High precision on math | Expensive human labeling |
| **Math-Shepherd [8]** | Per-step | Automated Monte Carlo rollouts | Zero human step labels | High rollout compute cost |
| **Weaver [5]** | Ensemble of weak verifiers | Unlabeled weak verifier scores | Shrinks gen-verif gap | Correlated weak-verifier errors |

## Matrix 3: Feedback, Tools & Alignment (L4)
| Method / Paper | Feedback Source | Weight Update? | Strengths | Risk |
|---|---|---|---|---|
| **ReAct [9]** | Environment / tool observations | No (in-context) | Grounded multi-step tool use | Context bloat, error spirals |
| **RLEF [10]** | Sandboxed code execution | Yes (PPO w/ env masking) | Learns multi-turn debugging | Reward hacking public tests |
| **Constitutional AI [11]** | Written principles + AI judge | Yes (SL-CAI + RL-CAI) | Scalable harmlessness | Sycophancy / judge bias |

## Matrix 4: Multi-Step Planning & Tree Search (L5)
| Method / Paper | Search Topology | Adaptation Mechanism | Key Innovation |
|---|---|---|---|
| **SWiRL [12]** | Step-wise synthetic RL | Process-filtered sub-trajectories | Cross-task tool/reasoning transfer |
| **LATS [13]** | MCTS + verbal reflection | UCT value + env feedback | Unifies acting, reasoning & search |
| **ADaPT [15]** | Recursive AND/OR tree | Decompose *only on failure* | Avoids over-decomposing easy tasks |
| **AB-MCTS [16]** | Dynamic width vs. depth | Bayesian posterior over node value | Optimal explore-wider vs. go-deeper |
| **SPRINT [14]** | Parallel plan + execution | Interleaved async scheduling | Cuts end-to-end latency |

## Matrix 5: Train-Time RL Scaling (L6)
| Method / Paper | Critic Model? | Negative Gradient? | Key Stabilization Mechanism |
|---|---|---|---|
| **STaR [17]** | No | No (filtered SFT) | Ground-truth rationalization + base reset |
| **PPO [S2]** | Yes (full-size) | Yes | Clipped surrogate + GAE |
| **GRPO [18]** | No (group baseline) | Yes | Group-relative $\hat{A}_i$ + Schulman KL |
| **DAPO [19]** | No (group baseline) | Yes | Clip-Higher, Dynamic Sampling, Token-Level Loss, Overlong Shaping |

## Matrix 6: Open-Ended Evolution & Discovery (L7)
| System / Paper | Search Target | Fitness Signal | Scope |
|---|---|---|---|
| **ADAS [20]** | Python agent `forward()` | Validation benchmark accuracy | General agent scaffolds |
| **The AI Scientist [21]** | End-to-end ML papers | Calibrated LLM peer review | Open-ended ML research |
| **AlphaEvolve [22]** | Multi-function algorithms | Deterministic evaluation cascade | Math, kernels, systems heuristics |

## Matrix 7: Agent Memory & Context Systems (L14)
| System / Paper | Storage Layer | Update Timing | Primary Benefit |
|---|---|---|---|
| **MemGPT [30]** | Working + Recall + Archival | Online (agent tool calls) | Unbounded stateful sessions |
| **Cartridges [29]** | Compact distilled KV cache | Offline self-study | $>30\times$ HBM memory reduction |
| **CacheBlend [31]** | Fused non-prefix RAG KV | Online (top-15% HKVD) | $2.2\times$–$3.3\times$ faster RAG TTFT |

## Matrix 8: Long-Horizon Agent Benchmarks (L17)
| Benchmark / Paper | Target Domain | Core Metric | Anti-Contamination Design |
|---|---|---|---|
| **METR [32]** | Software / ML / cyber tasks | $H_{50}$ & $H_{80}$ human-time horizon | Private / varied task suites |
| **GDPval [33]** | 44 real-world occupations | Blind expert pairwise win-rate | Real professional deliverables |
| **DeepScholar-Bench [34]** | Live research synthesis | Synthesis + Retrieval + Verifiability | Continuously pulled new arXiv papers |
