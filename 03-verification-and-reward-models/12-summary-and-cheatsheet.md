# 12 — Summary & Cheatsheet (Module 03)

- **ORM:** Scores full solution $r(p, s)$; cheap labels, vulnerable to false-positive reasoning [6].
- **PRM:** Scores every step $r(p, s_{\le i})$; aggregate via $\prod_i r_i$ or $\min_i r_i$ [7].
- **Math-Shepherd:** Auto-labels PRMs via Monte Carlo rollouts: $y^{\text{HE}} = \mathbb{I}(\exists j: a_j = a^*)$, $y^{\text{SE}} = \frac{1}{N}\sum_j \mathbb{I}(a_j = a^*)$ [8].
- **Weaver:** Ensembles diverse weak verifiers via weak supervision + distills into a 400M cross-encoder [5].
- **Bayes Log-Odds Weight:** $w_m = \ln\big(\alpha_m / (1 - \alpha_m)\big)$.

Next: [Module 04: Tool Use, ReAct & RLEF](../04-tool-use-react-and-rlef/README.md).
