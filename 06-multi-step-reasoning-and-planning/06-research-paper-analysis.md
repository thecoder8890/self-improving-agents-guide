# 06 — Research Paper Analysis (Lecture 5)

1. **SWiRL** (Goldie et al., 2025) [12]: Two-stage synthetic trajectory generation + step-wise offline RL; process-filtered training beats outcome-only filtering and achieves +16.9% relative zero-shot transfer from HotPotQA to GSM8K (+9.2% reverse).
2. **LATS** (Zhou et al., ICML 2024) [13]: Unifies MCTS, environment observations, LLM value scoring, and verbal reflection; reaches 92.7%–94.4% Pass@1 on HumanEval (GPT-4) and doubles ReAct on HotPotQA (GPT-3.5).
3. **SPRINT** (2025) [14]: Interleaves planning with parallelized execution of independent reasoning/tool subtasks to reduce inference latency.
4. **ADaPT** (Prasad et al., NAACL 2024) [15]: Recursive as-needed decomposition only when flat execution fails; improves GPT-3.5 by up to +28.3% (ALFWorld), +27% (WebShop), and +33% (TextCraft).
5. **Wider or Deeper? / AB-MCTS** (Inoue et al., NeurIPS 2025 Spotlight) [16]: Bayesian adaptive branching tree search (`GEN` node) dynamically trading off widening vs. deepening under fixed API budgets.
