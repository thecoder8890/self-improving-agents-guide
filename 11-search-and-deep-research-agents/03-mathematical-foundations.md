# 03 — Mathematical Foundations

## 1. Behavioral Clustering & Cluster Posterior
Let $\mathcal{S} = \{p_1, \dots, p_M\}$ be the programs surviving public tests, and let $\mathbf{u} = (u_1, \dots, u_L)$ be synthetic test inputs. Define the behavioral signature of program $p$ as $\phi(p) = (p(u_1), \dots, p(u_L))$. Partition $\mathcal{S}$ into equivalence classes $C_1, \dots, C_K$ where $p, p' \in C_k \iff \phi(p) = \phi(p')$.

Under AlphaCode's frequency prior, cluster probability is proportional to size:
$$\hat{P}(C_k) = \frac{|C_k|}{M}$$

Under AlphaCode 2's learned scoring model $s_\psi(p)$, cluster score aggregates weighted confidence:
$$S(C_k) = \sum_{p \in C_k} \exp\big(\beta \, s_\psi(p)\big)$$

- **Numerical Example:** Suppose $M = 10$ surviving programs form 3 behavioral clusters: $|C_1| = 5$ (mean score $0.4$), $|C_2| = 4$ (mean score $0.9$), $|C_3| = 1$ (mean score $0.2$). With $\beta = 2$:
  - Pure majority vote selects $C_1$ ($5 > 4$).
  - AlphaCode 2 scoring computes $S(C_1) = 5 e^{0.8} \approx 11.13$ vs. $S(C_2) = 4 e^{1.8} \approx 24.20$, correctly promoting the higher-quality cluster $C_2$.

## 2. Iterative Agentic Retrieval Process (Search-o1)
A reasoning trajectory alternates internal thought segments $z_t$ and distilled search observations $o_t = \text{RiD}(q_t, \mathcal{R}(q_t), z_{1:t})$:

$$P(y, z_{1:T}, q_{1:T} \mid x) = \prod_{t=1}^{T} \pi_\theta(z_t, q_t \mid x, z_{<t}, o_{<t}) \cdot \pi_\theta(y \mid x, z_{1:T}, o_{1:T})$$

Because RiD compresses $|\mathcal{R}(q_t)|$ tokens into $|o_t| \ll |\mathcal{R}(q_t)|$, the effective context length grows linearly in *hops* rather than exploding in raw document length.
