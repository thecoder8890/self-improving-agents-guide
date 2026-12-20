# 03 — Mathematical Foundations

## 1. Multi-Objective Evolutionary Fitness in AlphaEvolve
AlphaEvolve evaluates each candidate program $P$ via a vector of deterministic metrics $\mathbf{h}(P) = (h_1(P), \dots, h_m(P))$ (e.g., correctness, asymptotic score, runtime latency, memory footprint). When optimizing a primary objective $h_1$ subject to hard validity constraints $g_j(P) = 1$:

$$F(P) = \begin{cases} h_1(P) + \sum_{k=2}^{m} w_k h_k(P) & \text{if } \prod_j g_j(P) = 1 \\ -\infty & \text{otherwise} \end{cases}$$

- **Intuition:** Hard constraints (mathematical exactness, passing unit tests) act as an absolute gate—no amount of speed can compensate for a wrong matrix multiplication algorithm.

## 2. Evaluation Cascade Expected Cost
Suppose a candidate passes a cheap stage-1 filter (cost $c_1$) with probability $p_1$, and only passing candidates run an expensive stage-2 benchmark (cost $c_2 \gg c_1$). The expected evaluation cost per candidate is:

$$\mathbb{E}[C] = c_1 + p_1 c_2$$

- **Numerical Example:** If $c_1 = 0.05\text{ s}$ (syntax + 3 small unit tests), $c_2 = 30\text{ s}$ (full hardware benchmark), and $p_1 = 0.15$ (85% of mutations fail early), then:
  $$\mathbb{E}[C] = 0.05 + 0.15 \times 30 = 4.55\text{ s}$$
  This achieves a **$6.6\times$ speedup** over running the full benchmark on every candidate, allowing $6.6\times$ more evolutionary generations for the same compute budget.

## 3. Island-Based Selection with Migration
With $I$ independent islands, each island $i$ selects a parent program $P$ via softmax over fitness (Boltzmann selection) with temperature $\tau$:

$$\mathbb{P}(P \mid \text{island } i) = \frac{\exp(F(P) / \tau)}{\sum_{P' \in \mathcal{A}_i} \exp(F(P') / \tau)}$$

Periodically, top elites migrate between islands, allowing independently evolved ideas to cross-pollinate without collapsing global population diversity.
