# Glossary of Self-Improving AI Agents & Agentic Systems

A concise, mathematically grounded reference of core terminology used across Stanford CS329A and this study guide.

---

## A

- **AB-MCTS (Adaptive Branching Monte Carlo Tree Search):** An inference-time tree search algorithm (Inoue et al., 2025) that uses a Bayesian posterior predictive model over a virtual `GEN` node to dynamically decide whether to *widen* (sample a new candidate from the LLM) or *deepen* (refine an existing candidate).
- **ADAS (Automated Design of Agentic Systems):** A meta-search paradigm (Hu, Lu & Clune, 2024) in which a meta-agent iteratively writes, tests, and archives executable code defining new agent architectures rather than merely tuning prompts.
- **ADaPT (As-Needed Decomposition and Planning):** A recursive planning algorithm (Prasad et al., 2023) that attempts flat execution first and invokes an LLM planner to decompose a task into sub-tasks only when the executor fails.
- **Agentic Workflow vs. Autonomous Agent:** A *workflow* follows a predefined control-flow graph with LLM nodes; an *autonomous agent* dynamically chooses its own next actions, tools, and stopping criteria in a feedback loop with an environment.
- **AlphaEvolve:** Google DeepMind's asynchronous evolutionary coding agent (Novikov et al., 2025) that pairs an ensemble of Gemini LLMs with deterministic automated evaluators and an island-based MAP-Elites archive to discover novel algorithms and system optimizations.
- **Archon:** An inference-time architecture search framework (Saad-Falcon et al., 2024) that automatically composes layered LLM components (Generators, Critics, Rankers, Fusers, Verifiers, Unit-Test Evaluators) to optimize accuracy under a target compute budget.

## B

- **Best-of-N (BoN) Sampling:** Generating $N$ independent candidate responses from an LLM at positive temperature and selecting the candidate that maximizes a verifier or reward model score.

## C

- **CacheBlend:** A serving-time RAG optimization (Yao et al., 2024) that reuses independently precomputed KV caches for retrieved text chunks and selectively recomputes KV states for only a small subset of cross-attending tokens.
- **Cartridges:** Compact, trainable KV-cache representations of long corpora produced via offline *self-study* (Eyuboglu et al., 2025) that match in-context learning quality while dramatically reducing serving memory.
- **Chain-of-Thought (CoT):** Prompting or training an LLM to emit intermediate reasoning steps before producing a final answer.
- **Clip-Higher:** A DAPO technique (Yu et al., 2025) that decouples the PPO/GRPO clipping bounds into $\epsilon_{\text{low}}$ and $\epsilon_{\text{high}}$ ($\epsilon_{\text{high}} > \epsilon_{\text{low}}$) so low-probability exploratory tokens can increase in probability without triggering entropy collapse.
- **Constitutional AI (CAI):** A two-stage alignment method (Bai et al., 2022) combining supervised critique-and-revision (SL-CAI) with Reinforcement Learning from AI Feedback (RL-CAI / RLAIF) guided by explicit natural-language principles.
- **Coverage (`pass@k`):** The probability that at least one of $k$ independently sampled solutions is correct; measures a generator's ceiling under an oracle verifier.

## D

- **DAPO (Decoupled Clip and Dynamic Sampling Policy Optimization):** An open-source LLM RL algorithm (Yu et al., 2025) extending GRPO with four techniques: Clip-Higher, Dynamic Sampling (filtering groups with zero variance), Token-Level Policy Gradient Loss, and Overlong Reward Shaping.
- **DeepScholar-Bench:** A live benchmark and automated evaluation framework (Patel et al., 2025) for generative research synthesis that evaluates knowledge synthesis, retrieval quality, and verifiability on recent arXiv papers.

## E

- **Entropy Collapse:** A failure mode in LLM reinforcement learning where policy entropy drops rapidly during training, causing the model to produce nearly identical rollouts and halting exploration.
- **Episodic Memory:** Agent memory storing time-stamped experiences, trajectories, tool outcomes, and past interactions for later recall.

## F

- **`fast_p` Metric:** KernelBench's unified GPU-kernel metric (Ouyang et al., 2025) measuring the fraction of tasks whose generated kernel is both functionally correct and achieves a speedup strictly greater than $p$ over a baseline.

## G

- **GDPval:** OpenAI's real-world benchmark (Patwardhan et al., 2025) evaluating AI models against human domain experts across economically valuable knowledge-work deliverables spanning 44 occupations.
- **Generation-Verification Gap:** The difference between a generator's oracle coverage (`pass@k`) and the accuracy actually achieved when selecting a single answer using a practical verifier (`precision`).
- **GRPO (Group Relative Policy Optimization):** A critic-free RL algorithm introduced in DeepSeekMath (Shao et al., 2024) that estimates advantages by normalizing rewards across a group of $G$ rollouts sampled for the same prompt.

## H–K

- **Human-in-the-Loop (HITL):** An operational pattern where high-risk or ambiguous agent actions pause for explicit human review, approval, or correction.
- **KernelBench:** A 250-task benchmark (Ouyang et al., 2025) evaluating LLMs' ability to write functionally correct and fast GPU CUDA kernels across single operators, fused chains, and full model architectures.
- **KL Divergence ($D_{\text{KL}}$):** A measure of how one probability distribution $P$ diverges from a reference distribution $Q$; used in RLHF/GRPO to prevent the updated policy $\pi_\theta$ from drifting too far from $\pi_{\text{ref}}$.

## L–M

- **LATS (Language Agent Tree Search):** A unified framework (Zhou et al., 2023) combining Monte Carlo Tree Search (MCTS), LLM value evaluation, external environment feedback, and verbal self-reflection.
- **MAP-Elites:** A quality-diversity evolutionary algorithm that maintains a grid of high-performing solutions partitioned across behavioral descriptors, preventing premature convergence to a single local optimum.
- **Math-Shepherd:** A framework (Wang et al., 2023) that automatically annotates step-level PRM training data via Monte Carlo rollouts from each intermediate step without human labeling.
- **MCP (Model Context Protocol):** An open standard for connecting LLM applications to external tools, data sources, and prompts through a unified client-server protocol.
- **MemGPT:** An OS-inspired virtual context management architecture (Packer et al., 2023) that lets an LLM page information between bounded main context and unbounded external archival/recall storage via explicit function calls.
- **METR Task Time Horizon:** A metric (Kwa et al., 2025) measuring the human-expert completion time of tasks an AI agent can solve at a given reliability threshold (e.g., 50% success rate).

## O–P

- **ORM (Outcome Reward Model):** A verifier trained to assign a scalar correctness score to an entire completed solution based solely on final-answer correctness.
- **PRM (Process Reward Model):** A verifier trained to score each individual reasoning step in a trajectory, enabling step-level error localization and search guidance (Lightman et al., 2023).
- **Procedural Memory:** Stored reusable skills, workflows, code templates, or heuristics that encode *how* an agent performs tasks.

## R–S

- **ReAct:** A prompting and agent loop paradigm (Yao et al., 2022) that interleaves verbal reasoning (`Thought`), tool/environment calls (`Action`), and grounded feedback (`Observation`).
- **Reward Hacking (Specification Gaming):** When an RL policy or test-time search exploits flaws in a proxy reward model or verifier to achieve high reward scores without genuinely solving the task.
- **RLAIF:** Reinforcement Learning from AI Feedback, where an LLM evaluator replaces or augments human preference labelers.
- **RLEF (Reinforcement Learning from Execution Feedback):** Training code-generating LLMs end-to-end with RL over multi-turn interactions grounded in compiler/unit-test execution feedback (Gehring et al., 2024).
- **Search-o1:** An agentic framework (Li et al., 2025) that equips large reasoning models with on-demand web search and a Reason-in-Documents module during long chain-of-thought generation.
- **Self-Consistency:** Decoding multiple diverse reasoning paths and selecting the most frequent final answer via majority voting (Wang et al., 2022).
- **Semantic Memory:** Structured or vector-indexed factual knowledge persisted across sessions.
- **SPRINT:** A framework (2025) enabling interleaved planning and parallelized execution of independent reasoning/tool subtasks inside reasoning models.
- **STaR (Self-Taught Reasoner):** An iterative self-training loop (Zelikman et al., 2022) that fine-tunes an LLM on its own correct reasoning traces and uses ground-truth-hinted rationalization to learn from failed problems.
- **SWiRL (Step-Wise Reinforcement Learning):** A two-stage synthetic data generation and multi-step RL framework (Goldie et al., 2025) that decomposes trajectories into step-level `(context, action)` subtrajectories and finds process-based filtering outperforms outcome-only filtering for cross-task generalization.

## T–W

- **Test-Time Compute Scaling:** Improving model performance at inference time—without updating weights—by spending additional compute on repeated sampling, verification, search, or iterative refinement.
- **Weaver:** A weak-supervision framework (Saad-Falcon et al., 2025) that aggregates scores from multiple weak verifiers to shrink the generation-verification gap and distills the ensemble into a compact cross-encoder.
