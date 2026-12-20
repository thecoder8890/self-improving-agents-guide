# 11 — Interview Questions (Module 02)

## Q1. Why can a smaller model with Best-of-N beat a 14× larger model, and where does that break down?
**Strong Answer:** When a smaller model has non-zero probability $p > 0$ of generating a valid solution, repeated sampling amplifies coverage as $1 - (1-p)^k$ while costing far fewer FLOPs per token. Under an accurate verifier (or PRM search), this beats a much larger single-shot model [1][3]. It breaks down in two regimes: (1) very hard problems where $p \approx 0$ (no amount of sampling recovers missing knowledge), and (2) massive serving traffic ($R \gg 1$) where amortizing pre-training FLOPs across billions of queries is cheaper than multiplying inference FLOPs on every query.

## Q2. Why does Self-Consistency (majority voting) plateau as $N$ grows large?
**Strong Answer:** Majority voting converges to the **mode** of the model's output distribution, not necessarily the ground truth. If a model assigns 40% probability to a systematic misconception and 15% to the correct answer, increasing $N$ from 50 to 1,000 actually makes majority voting *more* confident in the wrong answer. Overcoming this requires an external or learned verifier whose errors are less correlated with the generator's biases.

## Q3. Compare Parallel Best-of-N, PRM Beam Search, and Sequential Revision.
**Strong Answer:** Parallel Best-of-N maximizes diversity and parallelizes latency, but wastes tokens completing doomed trajectories. PRM Beam Search prunes flawed reasoning steps early, focusing compute on promising prefixes—ideal for medium/hard multi-step problems when a reliable PRM exists. Sequential Revision is cheapest on easy problems where a single draft is close to correct, but struggles to escape bad initial approaches on hard problems.

## Q4. How would you build a difficulty estimator for compute-optimal test-time routing in production?
**Strong Answer:** Use a low-overhead proxy before committing heavy compute: (1) sample 2 fast drafts and measure semantic/answer agreement (high agreement $\to$ easy, stop early); (2) check token-level entropy / log-prob margin; or (3) train a lightweight classifier (e.g., 100M–400M encoder) on historical `(prompt, solved_at_N)` logs to predict the minimum budget $N^*$ needed.

## Q5. Explain Archon's core insight vs. standard Best-of-N.
**Strong Answer:** Standard Best-of-N fixes a single model and a single selection operator. Archon [2] treats inference-time scaling as a composable search space over multiple generators, critics, rankers, fusers, and unit-test evaluators—automatically discovering task-specific multi-model pipelines that outperform individual frontier models.
