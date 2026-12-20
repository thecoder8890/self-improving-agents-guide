# Homework 2 — Reference Solutions

## Problem 1
Environment tokens are sampled from the external world $P_{\text{env}}(o_t \mid a_t)$, not from the policy $\pi_\theta$. Including them in $\nabla_\theta \log \pi_\theta(o_t)$ forces the LLM to imitate stack traces/error outputs and corrupts credit assignment.

## Problem 2
Upfront static decomposition pays planning + 3-step execution overhead on all 100% of tasks (including the 70% easy ones, often introducing decomposition errors). ADaPT executes flat first (1 call on the 70% easy tasks) and only pays decomposition overhead on the 30% failed tasks.

## Problem 3
1. For `[1, 1, 0, 0]`: $\mu = 0.5, \sigma = 0.5 \implies \hat{A} = [+1, +1, -1, -1]$. For `[1, 1, 1, 1]`: $\mu = 1, \sigma = 0 \implies \hat{A} = [0, 0, 0, 0]$.
2. Zero-variance groups contribute zero policy gradient while still wasting forward/backward compute; DAPO dynamically resamples until every group in the batch has $0 < \sum r_i < G$.
3. Under sample-level averaging ($1/|o_i|$), each token in a 1,000-token wrong rollout gets $10\times$ smaller gradient magnitude than each token in a 100-token rollout—allowing verbose gibberish to escape penalty. Token-level normalization divides by total tokens across the group $\sum_i |o_i|$, weighting every token equally.
