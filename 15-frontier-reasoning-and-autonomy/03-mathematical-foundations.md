# 03 — Mathematical Foundations

## 1. Neuro-Symbolic Proof Search Value Function
In formal theorem proving (e.g., Lean 4 / AlphaProof), each proof state $s$ is a list of remaining subgoals. Search maximizes the probability of closing all goals within budget $B$:

$$V^*(s) = \max_{a \in \mathcal{A}(s)} \left[ \mathbb{I}(\text{Next}(s, a) = \emptyset) + \gamma \, \mathbb{I}(\text{Next}(s, a) \neq \text{Err}) \, V^*(\text{Next}(s, a)) \right]$$

- **Intuition:** Invalid tactics immediately return `Err` from the formal kernel (zero hallucination), pruning invalid branches deterministically.

## 2. Flow Matching for Continuous Robotics Actions (VLA)
To generate smooth continuous motor chunks $\mathbf{a} \in \mathbb{R}^{H \times d}$ conditioned on visual-language observation $o$, conditional flow matching trains a velocity field $v_\theta(\mathbf{a}_\tau, \tau \mid o)$ along linear interpolation $\mathbf{a}_\tau = \tau \mathbf{a}_1 + (1 - \tau) \mathbf{a}_0$ ($\mathbf{a}_0 \sim \mathcal{N}(0, I)$, $\tau \in [0, 1]$):

$$\mathcal{L}_{\text{FM}}(\theta) = \mathbb{E}_{\tau, \mathbf{a}_0, \mathbf{a}_1} \Big[ \big\| v_\theta(\mathbf{a}_\tau, \tau \mid o) - (\mathbf{a}_1 - \mathbf{a}_0) \big\|_2^2 \Big]$$

- **Why not discrete token argmax?** Continuous flow-matching heads capture multimodal motor distributions (e.g., grasping an object from the left *or* right without averaging into a collision) at 50 Hz control frequencies.
