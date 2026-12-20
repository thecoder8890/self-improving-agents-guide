# 02 — Detailed Theoretical Explanation

## 1. SWiRL: Step-Wise RL for Reasoning & Tool Use (Goldie et al., 2025) [12]
- **Stage 1 (Synthetic Trajectory Generation & Decomposition):** An LLM solves tasks with tools (search, calculator) to generate multi-step trajectories, which are decomposed into step-level `(context, action)` subtrajectories.
- **Process vs. Outcome Filtering:** Goldie et al. compare unfiltered, outcome-filtered, process-filtered, and process+outcome-filtered data. Crucially, **process-filtered** RL—retaining steps judged reasonable even when the final answer was wrong—yields the strongest **cross-task generalization**: training exclusively on HotPotQA (text QA) improves zero-shot **GSM8K (math) accuracy by +16.9% relative**, and training on GSM8K improves HotPotQA by **+9.2%** [12].

## 2. LATS: Language Agent Tree Search (Zhou et al., ICML 2024) [13]
LATS unifies reasoning, acting, and planning via 6 MCTS operations: **Selection (UCT) $\to$ Expansion ($n$ actions + env observations) $\to$ Evaluation (LM score + self-consistency) $\to$ Simulation $\to$ Backpropagation $\to$ Verbal Reflection** on failed trajectories. On HumanEval with GPT-4, LATS reaches **92.7%–94.4% Pass@1**, and doubles ReAct's performance on HotPotQA with GPT-3.5 [13].

## 3. ADaPT: As-Needed Decomposition (Prasad et al., NAACL 2024) [15]
Upfront static plans often over-decompose easy tasks (accumulating decomposition errors) or under-decompose hard ones. **ADaPT** runs a flat executor first; only upon failure does it invoke an LLM planner to decompose the failed task into an `AND`/`OR` sequence of subtasks recursively up to depth $d_{\max}$. Across ALFWorld, WebShop, and TextCraft, ADaPT lifts GPT-3.5 success rates by up to **+28.3%, +27%, and +33%** points [15].

## 4. SPRINT (2025) [14] & AB-MCTS (*Wider or Deeper?*, NeurIPS 2025 Spotlight) [16]
- **SPRINT [14]:** Interleaves planning and **parallelized execution** inside reasoning models so independent subtasks run concurrently, cutting wall-clock latency without losing accuracy.
- **AB-MCTS [16]:** Standard MCTS fixes branching width upfront. Because LLMs can always generate *another* distinct candidate from any node, Inoue et al. attach a virtual `GEN` node to every tree node and use Bayesian posterior predictive sampling (**AB-MCTS-M** / **AB-MCTS-A**) to adaptively decide whether to **widen** (sample a fresh sibling) or **deepen** (refine an existing child), outperforming both repeated sampling and standard MCTS under equal API budgets [16].
