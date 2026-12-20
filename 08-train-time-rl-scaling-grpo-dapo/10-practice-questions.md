# 10 — Practice Questions (Module 08)

> Solutions are stored in [`practice-questions/solutions/module-08-solutions.md`](../practice-questions/solutions/module-08-solutions.md).

## Part A: Multiple-Choice Questions (10)
1. How does GRPO [18] eliminate the PPO critic network?
   - A) It removes rewards altogether
   - B) It samples a group of $G$ rollouts per prompt and normalizes each rollout's reward using the group's mean and standard deviation
   - C) It uses supervised fine-tuning only
   - D) It sets $\gamma = 0$
2. What failure mode does DAPO's **Clip-Higher** ($\epsilon_{\text{high}} > \epsilon_{\text{low}}$) specifically combat [19]?
   - A) Vanishing embeddings
   - B) Entropy collapse caused by the symmetric upper clip suppressing low-probability exploratory tokens
   - C) GPU memory fragmentation
   - D) Tokenizer mismatch
3. Why does DAPO filter out groups where all $G$ rollouts are correct or all are wrong (Dynamic Sampling)?
   - A) Their group-relative advantages are identically zero, contributing no policy gradient
   - B) They cause NaN in softmax
   - C) They are too short
   - D) They violate JSON syntax
4. What bias does GRPO's sample-level loss averaging introduce compared to DAPO's token-level loss [19]?
   - A) Short responses get zero weight
   - B) Individual tokens in long responses receive smaller gradient weights than tokens in short responses, weakening penalties on long rambling/incorrect chains
   - C) It doubles memory usage
   - D) It disables clipping
5. In GRPO's unbiased KL estimator $\hat{D}_{\text{KL}} = 
ho - \log 
ho - 1$ (where $
ho = \pi_{\text{ref}}/\pi_\theta$), what is $\hat{D}_{\text{KL}}$ when $\pi_\theta = \pi_{\text{ref}}$?
   - A) $-1$
   - B) $0$
   - C) $1$
   - D) $\infty$
6. What did DeepSeekMath [18] find regarding code pre-training prior to math training?
   - A) Code training hurts math reasoning
   - B) Code training improves mathematical reasoning both with and without tool use
   - C) Code training only helps Python syntax
   - D) No measurable effect
7. Why does DAPO keep $\epsilon_{\text{low}}$ relatively small while raising $\epsilon_{\text{high}}$ [19]?
   - A) Raising $\epsilon_{\text{low}}$ would aggressively suppress token probabilities toward 0 and collapse the sampling space
   - B) Smaller $\epsilon_{\text{low}}$ uses less VRAM
   - C) $\epsilon_{\text{low}}$ only applies to prompt tokens
   - D) It is required by PyTorch
8. What is the purpose of DAPO's **Overlong Reward Shaping** [19]?
   - A) To reward the longest possible answer
   - B) To apply a smooth length-aware penalty near the truncation limit instead of noisy hard failure penalties on truncated valid reasoning
   - C) To remove the context window
   - D) To delete the EOS token
9. For a group of 4 rollouts with rewards `[1, 1, 1, 0]`, what is the advantage of the single failed rollout (ignoring $\delta$)?
   - A) $0.0$
   - B) $-\sqrt{3} \approx -1.732$
   - C) $-0.25$
   - D) $+1.0$
10. Which open-source RL framework was DAPO built on [19]?
    - A) Scikit-learn
    - B) `verl`
    - C) Flask
    - D) NumPy-only

## Part B: Short-Answer Questions (5)
1. Compare PPO, GRPO, and DAPO across memory footprint, advantage estimation, clipping, and loss normalization.
2. Explain quantitatively why symmetric clipping ($\epsilon = 0.2$) restricts low-probability tokens more severely than high-probability tokens.
3. Why does Dynamic Sampling improve training stability, and what compute cost does it introduce late in training?
4. Contrast GRPO's sample-level averaging vs. DAPO's token-level averaging on a group with one 20-token right answer and one 200-token wrong answer.
5. Why is the Schulman KL estimator $
ho - \log 
ho - 1$ guaranteed to be non-negative for all $
ho > 0$?

## Part C: Mathematical Problems (3)
1. Compute exact GRPO advantages for rewards `[1.0, 0.0, 0.0, 0.0]`.
2. Prove via calculus that $f(
ho) = 
ho - \ln 
ho - 1 \ge 0$ for all $
ho > 0$, with equality iff $
ho = 1$.
3. Suppose a group has 2 rollouts: $o_1$ (length 10, $\hat{A}_1 = +1$, per-token ratio $1.0$) and $o_2$ (length 100, $\hat{A}_2 = -1$, per-token ratio $1.0$). Compare the net objective value under GRPO sample-level averaging vs. DAPO token-level averaging.

## Part D: Practical Coding Exercises (2)
1. Extend `examples/grpo_dapo_lab.py` to implement DAPO's **Overlong Reward Shaping** linear soft penalty between $L_{\text{cache}}$ and $L_{\max}$.
2. Simulate 100 prompts with varying difficulty and measure what percentage of groups are filtered out by Dynamic Sampling when mean accuracy is 50% vs. 90%.

## Part E: Research Discussion Question (1)
As RLVR scales to longer horizons (10k+ tokens and multi-turn tool calls), is group-relative outcome advantage still sufficient, or do we need hybrid step-level credit assignment (combining SWiRL/PRMs with DAPO)?
