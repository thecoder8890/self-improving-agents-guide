# 02 — Detailed Theoretical Explanation

## 1. Why Re-Initialize from the Base Model Every Iteration? [17]
In STaR's outer loop (iteration $n = 1, 2, \dots, N$), Zelikman et al. fine-tune the **original pre-trained base model $M_0$** on the newly generated dataset rather than continually fine-tuning $M_{n-1}$. Continual fine-tuning on narrow self-generated traces causes severe overfitting and catastrophic forgetting; re-initializing from $M_0$ acts as a structural regularizer while accumulating better data each round.

## 2. Why Rationalization Matters
Pure rejection sampling (`keep only correct rollouts`) never produces training signal on hard problems where the current model's `pass@1` is near zero. **Rationalization** bridges this cold-start cliff by conditioning on the known answer $y^*$ to elicit a plausible backwards-engineered reasoning chain, dramatically accelerating convergence on harder subsets [17].

## 3. STaR vs. Full Online RL (Bridge to Module 08)
STaR is effectively **positive-only RL**: it maximizes log-likelihood on correct trajectories (`reward = 1`) and completely ignores failed trajectories (`reward = 0`). Because it applies **no negative gradient** to suppress plausible wrong reasoning paths, STaR eventually plateaus below full online RL algorithms like GRPO [18] and DAPO [19], which explicitly push down the probability of incorrect rollouts.
