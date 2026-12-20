# 11 — Interview Questions (Module 08)

## Q1. Why did GRPO replace PPO in modern open-source reasoning RL?
**Strong Answer:** PPO requires training and storing a critic network as large as the policy, which doubles memory and struggles with high-variance sparse terminal rewards. GRPO replaces the critic with empirical group-relative normalization across $G$ rollouts per prompt, halving actor-critic model memory and stabilizing sparse-reward optimization [18].

## Q2. Walk through all four DAPO innovations and the exact pathology each fixes.
**Strong Answer:** (1) **Clip-Higher** ($\epsilon_{\text{high}} > \epsilon_{\text{low}}$) fixes entropy collapse by allowing low-probability exploratory tokens to grow; (2) **Dynamic Sampling** removes zero-gradient all-0/all-1 groups; (3) **Token-Level Loss** fixes length bias where long wrong trajectories received diluted per-token penalties; (4) **Overlong Reward Shaping** smooths truncation penalties to prevent gradient noise [19].

## Q3. What happens in GRPO when a prompt is too easy or too hard?
**Strong Answer:** All $G$ rollouts receive identical rewards (`all 1` or `all 0`), making $\sigma = 0$ and $\hat{A}_i = 0$—wasting that prompt's forward/backward pass unless filtered via Dynamic Sampling [19].

## Q4. Why use $
ho - \log 
ho - 1$ instead of $-\log 
ho$ to estimate $D_{\text{KL}}(\pi_\theta \| \pi_{\text{ref}})$?
**Strong Answer:** $-\log 
ho$ is unbiased in expectation but has high variance and can be negative on individual samples. Adding $(
ho - 1)$ (whose expectation under $\pi_\theta$ is $0$) yields an unbiased, strictly non-negative, dramatically lower-variance KL estimator [18].

## Q5. How does DeepSeekMath's finding on code pre-training inform LLM data mixtures?
**Strong Answer:** Training on code before math improved mathematical reasoning both with and without Python tools, suggesting structured algorithmic syntax builds general multi-step reasoning priors [18].
