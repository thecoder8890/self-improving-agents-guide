# Reinforcement Learning Essentials for LLM Agents

## 1. Casting an LLM Agent as an MDP

An autonomous agent interacting with an environment (a Python interpreter, shell, browser, or verifier) is formalized as a finite-horizon Markov Decision Process $(\mathcal{S}, \mathcal{A}, P, R, \gamma)$:

- **State $s_t \in \mathcal{S}$:** The full prompt, reasoning trace, and tool observations accumulated up to step $t$.
- **Action $a_t \in \mathcal{A}$:** Either a single generated token $y_t \in \mathcal{V}$ (token-level RL such as PPO/GRPO) or a complete thought/tool-call turn (step-level RL such as SWiRL [12] and RLEF [10]).
- **Transition $P(s_{t+1} \mid s_t, a_t)$:** Deterministic token concatenation during generation; stochastic or deterministic external environment execution when invoking tools.
- **Reward $R(s_t, a_t)$:** Often **sparse** (binary correctness $r \in \{0, 1\}$ at trajectory completion in math/code) or **dense** (step-level PRM scores).
- **Policy $\pi_\theta(a_t \mid s_t)$:** The LLM with trainable weights $\theta$.

## 2. Policy Gradient Theorem (REINFORCE)

We maximize expected return $J(\theta) = \mathbb{E}_{\tau \sim \pi_\theta}[R(\tau)]$. Using the log-derivative trick $\nabla_\theta \pi_\theta = \pi_\theta \nabla_\theta \log \pi_\theta$:

$$\nabla_\theta J(\theta) = \mathbb{E}_{\tau \sim \pi_\theta}\!\left[\sum_{t=1}^{T} A_t \,\nabla_\theta \log \pi_\theta(a_t \mid s_t)\right]$$

- **$A_t = Q^{\pi}(s_t, a_t) - V^{\pi}(s_t)$** is the **advantage function**: how much better action $a_t$ performed compared to the expected baseline $V^\pi(s_t)$.
- **Why subtract a baseline?** Subtracting any state-dependent baseline $b(s_t)$ preserves unbiasedness ($\mathbb{E}[\nabla_\theta \log \pi_\theta(a_t \mid s_t)\, b(s_t)] = 0$) while dramatically reducing gradient variance.

## 3. Proximal Policy Optimization (PPO)

Vanilla policy gradients can take destructively large steps when reusing off-policy rollouts. PPO [S2] introduces the importance sampling ratio $r_t(\theta) = \frac{\pi_\theta(a_t \mid s_t)}{\pi_{\theta_{\text{old}}}(a_t \mid s_t)}$ and clips it to $[1-\epsilon, 1+\epsilon]$:

$$\mathcal{L}^{\text{CLIP}}(\theta) = \mathbb{E}_t\!\left[\min\!\Big(r_t(\theta) \hat{A}_t,\; \text{clip}\big(r_t(\theta), 1-\epsilon, 1+\epsilon\big) \hat{A}_t\Big)\right]$$

In LLM post-training, we also add a KL penalty against a frozen reference checkpoint $\pi_{\text{ref}}$ to prevent reward hacking and language degradation:

$$r^{\text{total}}(x, y) = R_\phi(x, y) - \beta \, D_{\text{KL}}\!\left(\pi_\theta(\cdot \mid x) \,\|\, \pi_{\text{ref}}(\cdot \mid x)\right)$$

### Numerical Example: PPO Clipping

Suppose $\epsilon = 0.2$, advantage $\hat{A}_t = +1.5$, and ratio $r_t(\theta) = 1.35$:
- Unclipped term: $1.35 \times 1.5 = 2.025$.
- Clipped ratio: $\text{clip}(1.35, 0.8, 1.2) = 1.2 \implies 1.2 \times 1.5 = 1.80$.
- $\min(2.025, 1.80) = 1.80$. The gradient with respect to $\theta$ becomes $0$, preventing the policy from over-updating on this token.

## 4. From PPO to GRPO and DAPO (Preview of Module 08)

PPO requires training a separate **critic (value) model** $V_\psi(s_t)$ roughly the same size as the LLM policy—doubling GPU memory. **GRPO** [18] eliminates the critic by sampling a group of $G$ rollouts per prompt and normalizing their rewards to form group-relative advantages. **DAPO** [19] then fixes GRPO's entropy collapse and length bias via **Clip-Higher** ($\epsilon_{\text{high}} > \epsilon_{\text{low}}$), **Dynamic Sampling**, and **Token-Level Loss**.

---
Next: [Probability & Optimization](probability-and-optimization.md)
