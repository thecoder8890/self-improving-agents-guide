# 10 — Practice Questions (Module 02)

> Solutions are stored in [`practice-questions/solutions/module-02-solutions.md`](../practice-questions/solutions/module-02-solutions.md).

## Part A: Multiple-Choice Questions (10)

1. What does **coverage (`pass@k`)** measure?
   - A) Average verifier score across $k$ samples
   - B) The probability that at least one of $k$ independent samples is correct
   - C) The latency of $k$ sequential turns
   - D) The fraction of tokens matching the reference answer
2. Why does the unbiased estimator $1 - \binom{n-c}{k}/\binom{n}{k}$ outperform $1 - (1 - c/n)^k$?
   - A) It requires fewer samples
   - B) It removes finite-sample downward bias when estimating `pass@k` from $n$ draws
   - C) It works without a verifier
   - D) It ignores duplicate answers
3. According to Brown et al. (*Large Language Monkeys*) [1], what happens to majority voting beyond several hundred samples in domains without automatic verifiers?
   - A) It approaches 100% linearly
   - B) It plateaus and falls increasingly behind oracle coverage
   - C) It matches formal theorem provers
   - D) Its cost drops to zero
4. According to Snell et al. [3], on **easy** problems with a fixed test-time budget, which strategy is generally more effective?
   - A) Broad beam search with width 64
   - B) Sequential revision
   - C) Random guessing
   - D) Disabling Chain-of-Thought
5. In Snell et al.'s FLOPs-matched evaluation on MATH [3], a smaller model using compute-optimal test-time scaling outperformed a model roughly how much larger?
   - A) $2\times$
   - B) $5\times$
   - C) $14\times$
   - D) $100\times$
6. In Schaeffer et al. [4], what produces macro-level power-law decay in dataset-averaged failure rate?
   - A) Quadratic attention complexity
   - B) Integrating single-problem exponential decays $(1-p_i)^k$ over heterogeneous problem difficulties
   - C) Using temperature $\tau = 0$
   - D) Weight decay during pre-training
7. In Archon [2], which component **must** occupy Layer 1 of every valid architecture?
   - A) Ranker
   - B) Fuser
   - C) Generator
   - D) Critic
8. In Archon [2], why must a Critic layer precede a Ranker or Fuser layer?
   - A) Critics are smaller models
   - B) The Critic's generated strengths/weaknesses serve as input context for ranking or fusion
   - C) Rankers cannot read prompts
   - D) Fusers only accept binary labels
9. When does scaling pre-training parameters remain more compute-efficient than scaling test-time compute [3]?
   - A) When inference query load $R \gg 1$ or on problems where the smaller model has near-zero base success
   - B) Always on easy problems
   - C) Whenever temperature is set to 0.7
   - D) Never
10. What happens if you run Best-of-N with temperature $\tau = 0$?
    - A) Maximum coverage
    - B) All $N$ samples are identical, wasting $(N-1)/N$ of the compute budget
    - C) The verifier automatically becomes a PRM
    - D) Power-law exponent $\alpha$ doubles

## Part B: Short-Answer Questions (5)
1. Distinguish **coverage** from **precision** and explain the **generation-verification gap**.
2. Explain why PRM beam search can outperform flat Best-of-N on hard multi-step math problems.
3. Describe the 7 modular LLM components in Archon [2] and their ordering rules.
4. Why does temperature tuning create a trade-off between single-sample quality (`pass@1`) and large-$k$ coverage (`pass@100`)?
5. How does prompt KV-cache sharing affect the FLOPs scaling of parallel Best-of-N?

## Part C: Mathematical Problems (3)
1. Given $n = 10$ samples with $c = 1$ correct solution, compute both the unbiased $\widehat{\text{pass}@3}$ and the biased plug-in $1 - (1 - 0.1)^3$.
2. A benchmark has 50% easy problems ($p = 0.8$) and 50% hard problems ($p = 0.05$). Compute exact dataset `pass@1`, `pass@10`, and `pass@50`.
3. A 7B model costs \$0.10 per 1M output tokens and achieves `pass@1 = 0.25`. A 70B model costs \$1.00 per 1M output tokens and achieves `pass@1 = 0.65`. Assuming an oracle unit-test verifier and equal output lengths, how many samples $k$ does the 7B model need to match 65% coverage, and how does its cost compare to 1 call of the 70B model?

## Part D: Practical Coding Exercises (2)
1. Extend `examples/test_time_scaling.py` to implement **early-stopping Self-Consistency** (stop sampling once any answer leads by a margin $m$ or exceeds confidence threshold) and measure average sample savings.
2. Plot `pass@k` vs. `k` on a log-log scale for $p \sim \text{Beta}(0.5, 5.0)$ across 500 synthetic problems and fit the empirical power-law slope $-\alpha$.

## Part E: Research Discussion Question (1)
How might an enterprise deploy an **Archon-style** multi-model inference pipeline under strict latency SLAs (e.g., < 2 seconds) where sequential Critic $\to$ Ranker $\to$ Fuser layers risk exceeding the latency budget?
