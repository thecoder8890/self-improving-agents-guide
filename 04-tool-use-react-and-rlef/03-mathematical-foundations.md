# 03 — Mathematical Foundations

## 1. ReAct Policy over Augmented Action Space [9]

Let $\hat{\mathcal{A}} = \mathcal{A} \cup \mathcal{L}$ be the union of external actions $\mathcal{A}$ and internal language thoughts $\mathcal{L}$. At step $t$, with context $c_t = (x, o_1, \hat{a}_1, \dots, o_{t-1}, \hat{a}_{t-1}, o_t)$:

$$\hat{a}_t \sim \pi_\theta(\hat{a}_t \mid c_t)$$

- If $\hat{a}_t \in \mathcal{L}$ (a thought), the external world state $s_t$ is unchanged ($o_{t+1} = \emptyset$) and context updates deterministically: $c_{t+1} = (c_t, \hat{a}_t)$.
- If $\hat{a}_t \in \mathcal{A}$ (a tool call), the environment executes $\hat{a}_t$ and emits $o_{t+1} \sim P_{\text{env}}(\cdot \mid s_t, \hat{a}_t)$.

## 2. Multi-Turn RLEF Objective [10]

In RLEF, an episode lasts up to $T$ turns of `(code_t, feedback_t)` with terminal hidden-test reward $R(\tau) \in \{0, 1\}$ (or $-1$ for invalid formatting, $+1$ for passing all hidden tests). Using PPO with a per-token KL penalty against reference policy $\pi_{\text{ref}}$, we maximize:

$$J_{\text{RLEF}}(\theta) = \mathbb{E}_{x \sim \mathcal{D},\, \tau \sim \pi_\theta}\!\left[R(\tau) - \beta \sum_{t=1}^{T} \sum_{j=1}^{|a_t|} \log \frac{\pi_\theta(a_{t,j} \mid h_{t,<j})}{\pi_{\text{ref}}(a_{t,j} \mid h_{t,<j})}\right]$$

**Crucial Masking Rule:** Environment observation tokens $o_t$ (compiler tracebacks, stdout) are **masked out** of the policy gradient loss—gradients flow *only* through model-generated tokens $a_{t,j}$!

## 3. Numerical Example: Multi-Turn Repair Gain vs. Token Cost

Suppose a model solves a coding task on Turn 1 with probability $p_1 = 0.40$. If Turn 1 fails, execution feedback lets a prompted model repair it on Turn 2 with $p_{2|\text{fail}}^{\text{prompt}} = 0.25$, whereas an RLEF-trained model repairs it with $p_{2|\text{fail}}^{\text{RLEF}} = 0.55$:
- **Prompted 2-turn solve rate:** $0.40 + (1 - 0.40)(0.25) = 0.40 + 0.15 = 0.55$ (55%).
- **RLEF 2-turn solve rate:** $0.40 + (1 - 0.40)(0.55) = 0.40 + 0.33 = 0.73$ (73%).
- **Expected turns per problem:** $1 + (1 - 0.40) = 1.60$ turns for both—meaning RLEF delivers **+18 percentage points** higher accuracy at the exact same turn budget!
