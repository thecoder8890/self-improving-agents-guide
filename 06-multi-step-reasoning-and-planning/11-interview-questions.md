# 11 — Interview Questions (Module 06)

## Q1. Compare ReAct, ADaPT, LATS, and AB-MCTS—when would you pick each?
**Strong Answer:** Use **ReAct** for short, linear 2–4 step tool tasks. Use **ADaPT** when task difficulty varies widely and you want flat execution on easy tasks with recursive decomposition only on failures [15]. Use **LATS** or **AB-MCTS** in reversible, verifiable environments (code/math/simulators) where exploring and refining multiple branches under a fixed API budget justifies higher compute [13][16].

## Q2. Why does SWiRL's finding on process-filtered RL matter for agent post-training?
**Strong Answer:** Outcome-only filtering throws away trajectories that had 90% valid planning/tool steps and 1 final arithmetic slip, and risks reinforcing lucky bad reasoning. Process filtering retains sound intermediate decisions, teaching transferable planning/tool-use skills that generalize across domains (HotPotQA $\to$ GSM8K +16.9% relative) [12].

## Q3. How do you handle irreversible actions inside a tree-search planner?
**Strong Answer:** Separate *planning/simulation* from *commitment*—execute speculative branches inside dry-run sandboxes, read-only replicas, or internal world models, and commit the winning action to the real world only after verification (or HITL approval).

## Q4. Explain how AB-MCTS decides between widening and deepening.
**Strong Answer:** It places a virtual `GEN` node at every parent and models score distributions for both `GEN` and existing child subtrees using Bayesian posterior predictives. If sampling from `GEN` beats existing children, it widens with a new LLM call; otherwise it deepens into the highest-potential child [16].

## Q5. What causes context contamination in tree search and how do you avoid it?
**Strong Answer:** Sharing mutable conversation state across branches leaks failed hypotheses into sibling branches. Prevent it by treating each tree node's trajectory as an immutable prefix snapshot (branch isolation).
