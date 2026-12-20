# 03 — Mathematical Foundations

## 1. Agent Interaction as a POMDP

Because an LLM agent rarely observes the complete internal state of an external system (e.g., hidden test cases, remote database state, or unseen files in a large repo), agent execution is formally a **Partially Observable Markov Decision Process (POMDP)** $(\mathcal{S}, \mathcal{A}, \mathcal{O}, T, \Omega, R, H)$:

- $\mathcal{S}$: latent environment state space
- $\mathcal{A} = \mathcal{A}_{\text{thought}} \cup \mathcal{A}_{\text{tool}}$: hybrid action space combining internal reasoning tokens and external tool calls
- $\mathcal{O}$: observation space returned by tools/environments
- $T(s_{t+1} \mid s_t, a_t)$: environment transition dynamics
- $\Omega(o_{t+1} \mid s_{t+1}, a_t)$: observation emission distribution
- $R(\tau) \in \mathbb{R}$: trajectory reward (often sparse terminal success minus compute cost)
- $H$: maximum step horizon

Let $h_t = (x, a_1, o_1, \dots, a_{t-1}, o_{t-1})$ denote the observable interaction history at step $t$. The probability of a full trajectory $\tau = (a_1, o_1, \dots, a_T, o_T)$ under policy $\pi_\theta$ is:

$$P_{\pi_\theta}(\tau \mid x) = \prod_{t=1}^{T} \pi_\theta(a_t \mid h_t)\, P_{\text{env}}(o_t \mid h_t, a_t)$$

- **Intuition:** The agent controls $\pi_\theta(a_t \mid h_t)$, while the environment controls $P_{\text{env}}(o_t \mid h_t, a_t)$. Notice that when computing policy gradients $\nabla_\theta \log P_{\pi_\theta}(\tau \mid x)$, the unknown environment dynamics $\log P_{\text{env}}$ vanish completely because they do not depend on $\theta$!

## 2. Compute-Adjusted Expected Utility

Real-world agents must balance task success against inference/tool cost. Define the compute-adjusted objective for a task distribution $\mathcal{D}$:

$$U(\pi_\theta, \mathcal{B}) = \mathbb{E}_{x \sim \mathcal{D},\, \tau \sim P_{\pi_\theta}(\cdot \mid x; \mathcal{B})}\!\Big[ R_{\text{task}}(x, \tau) - \lambda \, C(\tau) \Big]$$

- **$R_{\text{task}}(x, \tau) \in [0, 1]$:** Verified task correctness.
- **$C(\tau)$:** Compute cost (total tokens, API dollars, or wall-clock latency).
- **$\lambda \ge 0$:** Shadow price trading off cost against accuracy.
- **$\mathcal{B}$:** Inference-time budget (e.g., max steps $H$, sample count $N$).

## 3. Compounding Error Across Horizon $H$

Suppose an open-loop agent executes $H$ sequential steps, each succeeding independently with probability $p \in (0, 1)$ and with no error recovery. The probability of end-to-end success decays exponentially with horizon:

$$P(\text{success}_{\text{open}}) = p^H$$

Now introduce a per-step verifier with error-detection recall $d$ and a single local retry (also succeeding with probability $p$). The effective per-step success probability becomes:

$$p_{\text{eff}} = p + (1 - p)\, d\, p = p\big(1 + d(1 - p)\big)$$

### Step-by-Step Numerical Example

Consider a 10-step coding workflow ($H = 10$) where each step succeeds with $p = 0.85$:
1. **Open-loop (no verification):**
   $$P(\text{success}_{\text{open}}) = 0.85^{10} \approx 0.1969 \quad (19.7\%)$$
2. **Closed-loop with a verifier ($d = 0.90$) and 1 retry per failed step:**
   $$p_{\text{eff}} = 0.85 \times \big(1 + 0.90 \times 0.15\big) = 0.85 \times 1.135 = 0.96475$$
   $$P(\text{success}_{\text{closed}}) = 0.96475^{10} \approx 0.6986 \quad (69.9\%)$$

**Key Takeaway:** Adding a single verified retry loop raises end-to-end 10-step reliability from **19.7% to 69.9%**—a $3.5\times$ jump—without changing a single parameter of the base LLM. This compounding-horizon math explains why verification (Module 03) and execution feedback (Module 04) sit at the heart of CS329A.
