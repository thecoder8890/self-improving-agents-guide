# 10 — Practice Questions

1. **(Conceptual)** Why does searching over Turing-complete Python code strictly subsume prompt optimization and hyperparameter tuning?
2. **(Conceptual)** Explain the role of the **Archive** in Meta Agent Search [20]. What failure mode occurs if you only pass the single best previous agent to the Meta Agent?
3. **(Quantitative)** A candidate agent achieves 72% accuracy on $N = 50$ validation problems, beating a baseline at 66%. Compute the 95% confidence interval half-width for the candidate. Is this difference statistically reliable?
4. **(MAP-Elites)** Given 4 behavioral niches with current elite scores `[0.60, 0.75, 0.0, 0.68]`, a new candidate maps to niche 3 with fitness `0.62`. Does MAP-Elites accept it, and what is the new QD-Score?
5. **(Engineering)** Design two concrete guardrails to prevent an evolved agent program from causing runaway API costs or escaping its evaluation sandbox.
