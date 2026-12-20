# 03 — Mathematical Foundations

## 1. Upper Confidence Bound for Trees (UCT) in LATS [13]

When traversing from parent node $s$ to select child $s'$, LATS maximizes:

$$\text{UCT}(s, s') = V(s') + w \sqrt{\frac{\ln N(s)}{N(s')}}$$

- $V(s') \in [0, 1]$: mean backpropagated value of child $s'$.
- $N(s), N(s')$: visit counts of parent and child.
- $w > 0$: exploration weight (e.g., $w = 1.0$).

**LATS Composite State Value:** Combines an LLM self-evaluation score $V_{\text{LM}}(s)$ and a self-consistency score $V_{\text{SC}}(s)$:

$$V(s) = \lambda \, V_{\text{LM}}(s) + (1 - \lambda)\, V_{\text{SC}}(s)$$

### Numerical Example: UCT Selection
Suppose parent $s$ has $N(s) = 10$, $w = 1.0$, and two children:
- Child A: $V = 0.80, N = 8 \implies \text{UCT}(A) = 0.80 + \sqrt{\frac{\ln 10}{8}} = 0.80 + \sqrt{0.2878} = 1.3365$.
- Child B: $V = 0.55, N = 2 \implies \text{UCT}(B) = 0.55 + \sqrt{\frac{\ln 10}{2}} = 0.55 + \sqrt{1.1513} = 1.6230$.
UCT selects **Child B** to explore the under-visited branch before committing exclusively to Child A!

## 2. Adaptive Branching (AB-MCTS) Widening vs. Deepening [16]

At node $s$ with existing children $\{c_1, \dots, c_m\}$ and a virtual `GEN` node representing "generate a new child from $f_{\text{LLM}}$":
- Maintain a Bayesian posterior predictive over the score of `GEN` and each child subtree $T_{\text{sub}}(c_j)$.
- Draw one Thompson sample $	ilde{r}_{\text{GEN}}$ and $	ilde{r}_j$ for each child $j$.
- If $	ilde{r}_{\text{GEN}} > \max_j 	ilde{r}_j$, **widen** (call $f_{\text{LLM}}$ to create child $c_{m+1}$); otherwise **deepen** into $\arg\max_j 	ilde{r}_j$.
