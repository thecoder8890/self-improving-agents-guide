# 10 — Practice Questions (Module 06)

> Solutions are stored in [`practice-questions/solutions/module-06-solutions.md`](../practice-questions/solutions/module-06-solutions.md).

## Part A: Multiple-Choice Questions (10)
1. In SWiRL [12], which synthetic data filtering strategy produced the strongest cross-task generalization?
   - A) No filtering
   - B) Process-only filtering
   - C) Random 50% dropout
   - D) Length filtering
2. What distinguishes LATS [13] from Tree-of-Thoughts (ToT)?
   - A) LATS integrates external environment feedback and verbal self-reflection into MCTS
   - B) LATS uses greedy decoding only
   - C) ToT uses RL weight updates
   - D) LATS forbids tool calls
3. When does ADaPT [15] invoke its LLM planner to decompose a task?
   - A) Always before every step
   - B) Only as needed, when the flat executor fails and depth $< d_{\max}$
   - C) Only after the task succeeds
   - D) Randomly 10% of the time
4. What does setting $d_{\max} = 1$ in ADaPT [15] correspond to?
   - A) Full MCTS
   - B) The iterative flat executor-only baseline (ReAct)
   - C) Infinite recursion
   - D) Parallel SPRINT
5. What problem does AB-MCTS (*Wider or Deeper?* [16]) solve compared to standard MCTS?
   - A) Eliminates KV caches
   - B) Adaptively chooses between widening (sampling a fresh sibling via a `GEN` node) and deepening (refining an existing child)
   - C) Replaces LLMs with linear regression
   - D) Removes all scoring signals
6. What is the primary goal of SPRINT [14]?
   - A) Interleaved planning and parallelized execution of independent subtasks
   - B) Training reward models without labels
   - C) Compressing model weights to 2-bit
   - D) Generating synthetic images
7. In UCT $= V(s') + w\sqrt{\ln N(s) / N(s')}$, increasing $w$ causes the search to:
   - A) Exploit only the highest-value node
   - B) Explore under-visited branches more aggressively
   - C) Stop after 1 iteration
   - D) Ignore visit counts
8. Why is LATS difficult to apply directly to live production email/payment APIs?
   - A) UCT cannot be computed in Python
   - B) External side effects are irreversible, preventing state rollback during tree search
   - C) LLMs cannot emit JSON
   - D) MCTS requires GPUs
9. In SWiRL [12], training on HotPotQA alone improved zero-shot GSM8K performance by approximately:
   - A) 0.5%
   - B) 16.9% relative
   - C) 90% absolute
   - D) It degraded GSM8K
10. What are the two logical operators ADaPT uses to combine decomposed subtasks?
    - A) `XOR` and `NAND`
    - B) `AND` (all must succeed) and `OR` (any one succeeds)
    - C) `MAP` and `REDUCE`
    - D) `PUSH` and `POP`

## Part B: Short-Answer Questions (5)
1. Why did process-filtered data outperform outcome-filtered data for generalization in SWiRL [12]?
2. List the 6 operations of LATS [13] and explain how verbal reflection helps future tree trials.
3. Explain why ADaPT scales naturally with both executor capability and task complexity.
4. Contrast widening vs. deepening in AB-MCTS [16].
5. How does SPRINT [14] reduce wall-clock latency compared to sequential Chain-of-Thought?

## Part C: Mathematical Problems (3)
1. Parent node $s$ has $N(s) = 20$, $w = 1.4$. Child 1 has $V = 0.75, N = 12$; Child 2 has $V = 0.60, N = 3$. Compute $\text{UCT}(1)$ and $\text{UCT}(2)$.
2. If an `AND` decomposition splits a task into 3 independent subtasks each succeeding with probability $0.8$, what is the combined success probability? What if it is an `OR` decomposition of 3 alternative strategies each succeeding with probability $0.5$?
3. Compare wall-clock latency of executing 4 independent 1.5-second tool calls serially vs. in parallel with a 0.3-second planning overhead (SPRINT intuition).

## Part D: Practical Coding Exercises (2)
1. Extend `examples/planning_tree_lab.py` to add a `GEN` virtual node with Beta-Bernoulli Thompson sampling (mini AB-MCTS) and verify it widens when existing children have low scores.
2. Add an `OR`-logic test to `ADaPTController` where the first alternative fails and the second succeeds.

## Part E: Research Discussion Question (1)
How could you combine **ADaPT's** recursive decomposition with **SWiRL's** step-wise RL so an agent *learns* when to decompose versus execute directly rather than relying on hand-crafted prompts?
