# 02 — Detailed Theoretical Explanation

## 1. The Three Paradigms of Test-Time Compute

### 1.1 Parallel Sampling (Repeated Sampling / Best-of-N / Self-Consistency)
Generate $N$ independent trajectories $\{y^{(1)}, \dots, y^{(N)}\} \sim \pi_\theta(\cdot \mid x; \tau > 0)$:
- **Oracle / Automated Verifier (Code, Formal Math):** Execute each candidate against unit tests or a proof assistant; return the first passing solution.
- **Self-Consistency (Majority Voting) [S4]:** Extract the final answer $a^{(i)}$ from each trace and return $\arg\max_a \sum_{i=1}^N \mathbb{I}[a^{(i)} = a]$. Works well without a trained verifier, but plateaus past ~100 samples when systematic biases dominate [1].
- **Weighted Best-of-N:** Score each candidate with a verifier $V(x, y^{(i)})$ and pick either $\arg\max_i V(x, y^{(i)})$ or reward-weighted majority vote.

### 1.2 Step-Level Search (Beam Search & Lookahead with PRMs)
Instead of waiting until the end of a full trajectory, **Process Reward Models (PRMs)** [7] score partial prefixes after every reasoning step. In **Beam Search** with budget $N$ and beam width $M$ [3]:
1. Sample $N$ candidates for step 1; score with PRM; retain top $N/M$ prefixes.
2. Expand each surviving prefix $M$ times for step 2; score and prune back to $N/M$.
3. Repeat until termination.

### 1.3 Sequential Revision (Iterative Refinement)
Condition generation $y^{(t+1)}$ on prior attempts $(y^{(1)}, \dots, y^{(t)})$ and feedback. Sequential revision leverages cross-attempt context to fix localized mistakes, whereas parallel sampling explores disjoint modes of the distribution.

## 2. Compute-Optimal Allocation (Snell et al., 2024) [3]

A central insight of Snell et al. [3] is that **no single test-time strategy is optimal across all problem difficulties**:
- **Easy problems:** Base model already has high single-sample accuracy; sequential revision quickly polishes minor slips, whereas broad beam search wastes compute.
- **Medium problems:** A balanced mix of parallel sampling + PRM beam search yields the steepest gains.
- **Hard problems:** Sequential revision gets trapped in early conceptual errors; broad parallel exploration with PRM-guided tree/beam search is substantially more effective.
- **Pre-training vs. Test-Time Exchange:** Under a FLOPs-matched evaluation on MATH, Snell et al. [3] showed that compute-optimal test-time scaling on a smaller model can outperform a **14× larger** pre-trained model on problems where the smaller model has a non-trivial base success rate—while on extremely hard problems ($p \approx 0$) or very high inference-query loads ($R \gg 1$), investing FLOPs in pre-training remains superior.

## 3. Why Repeated Sampling Exhibits Power Laws (Schaeffer et al., 2025) [4]

Why does dataset-averaged failure rate $(1 - \text{pass}@k)$ decay roughly as a power law $k^{-\alpha}$ across orders of magnitude of $k$? Schaeffer et al. [4] demonstrate mathematically that even though any *single* problem's failure probability decays **exponentially** as $(1 - p_i)^k$, integrating exponential decays over a **heterogeneous distribution of problem difficulties** $p_i \sim f(p)$ (a Beta-like mixture where many problems have small but non-zero $p_i$) naturally produces a macro-level **power law**!

## 4. Inference-Time Architecture Search (Archon, Saad-Falcon et al., 2024/ICML 2025) [2]

Rather than hand-designing a single inference recipe, **Archon** treats inference-time scaling as a **layered architecture search** problem over 7 modular LLM components:
1. **Generator** (layer 1 only; single or multi-model ensemble)
2. **Critic** (produces strengths/weaknesses; must precede Ranker or Fuser)
3. **Ranker** (selects top-$K$ candidates)
4. **Fuser** (synthesizes multiple candidates into a stronger merged response)
5. **Verifier** (checks reasoning validity)
6. **Unit Test Generator** & **Unit Test Evaluator** (for coding/reasoning tasks)

Using Bayesian/architecture search over a validation split, Archon discovers task-specific pipelines that beat single-call all-source LLMs by **11.2 percentage points** on average using only open-source models [2].
