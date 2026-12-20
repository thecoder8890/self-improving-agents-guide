# Master Practice Questions — Worked Key Solutions (Modules 01–16)

- **Module 01:** An *agent* dynamically selects actions in a closed observation loop; a *workflow* follows a fixed developer-coded DAG. Self-improvement spans 3 axes: inference-time scaling, external memory, and weight training.
- **Module 02:** Unbiased `pass@k` = $1 - \binom{n-c}{k}/\binom{n}{k}$. Snell et al. [3] show sequential revision wins on easy/medium prompts while tree/beam search with a PRM wins on hard prompts.
- **Module 03:** PRMs score intermediate steps (`min` or `prod`), catching flawed reasoning that stumbles onto a right answer. Weaver [5] ensembles weak verifiers via latent accuracy weighting to shrink the generation-verification gap.
- **Module 04:** Masking environment tokens ($m_t=0$) prevents the LLM from maximizing likelihood on error tracebacks and ensures gradients credit only policy-generated actions.
- **Module 05:** Soft Bradley-Terry gradient w.r.t. $\Delta = r(y_A) - r(y_B)$ is $\hat{p} - p$, matching calibrated AI judge probabilities and avoiding overconfident updates on ambiguous pairs.
- **Module 06:** ADaPT decomposes *only when flat execution fails* (depth $< d_{\max}$), saving compute on easy tasks; LATS UCT balances exploitation $V(s')$ and exploration $w\sqrt{\ln N(s)/N(s')}$.
- **Module 07:** Filtered SFT on binary rewards $R \in \{0,1\}$ is algebraically equivalent to REINFORCE with baseline $b = 0$; rationalization breaks cold-start stagnation by conditioning on ground-truth hints.
- **Module 08:** GRPO eliminates the critic using group-relative $\hat{A}_i = (r_i - \mu_G)/(\sigma_G + \delta)$; DAPO adds Clip-Higher ($\epsilon_{\text{high}} > \epsilon_{\text{low}}$), Dynamic Sampling, Token-Level Loss, and Overlong Reward Shaping.
- **Module 09:** Searching over Turing-complete Python code subsumes prompt tuning by inventing new control flow; for $N=50, \hat{p}=0.72$, $\text{ME}_{95} = 1.96\sqrt{0.72 \times 0.28 / 50} \approx \pm 12.4\%$ (too wide to declare a 6-point gain significant).
- **Module 10:** Cascade expected cost for $c_1=0.1\text{s}, p_1=0.10, c_2=60\text{s}$ is $0.1 + 6.0 = 6.1\text{s}$ ($9.8\times$ speedup). Diff-based edits preserve working boilerplate and scale to full files.
- **Module 11:** Cluster scores for sizes `[6,4,2]` and scores `[0.2, 0.85, 0.5]` with $\beta=2$: $6 e^{0.4} \approx 8.95$, $4 e^{1.7} \approx 21.90$, $2 e^{1.0} \approx 5.44 \implies$ Cluster 2 wins.
- **Module 12:** For `[(1,10,5), (1,10,8), (1,10,12), (0,10,2), (1,10,6)]`, speedups are `[2.0, 1.25, 0.83, 5.0(invalid), 1.67]` $\implies \text{fast}_0 = 0.80$, $\text{fast}_1 = 0.60$, $\text{fast}_{1.5} = 0.40$.
- **Module 13:** 64 layers $\times 2 \times 8 \times 128 \times 2\text{ B} = 256\text{ KB/token}$; 100k tokens = 25.6 GB vs. 2k Cartridge = 0.512 GB ($50\times$ reduction).
- **Module 14:** $0.95^{40} = 12.85\%$. For $\beta_0=3.5, \beta_1=-1.0$: $H_{50} = e^{3.5} \approx 33.1\text{ min}$, $H_{80} = e^{3.5 - \ln 4} \approx 8.3\text{ min}$. Model A CPST = \$0.08, Model B CPST = \$0.20 (choose B if human review/failure cost exceeds \$0.12).
- **Module 15:** Formal kernels guarantee zero logical hallucinations during proof search, leaving **autoformalization** (informal spec $\to$ formal statement) as the key bottleneck.
- **Module 16:** Uncached multi-turn prompt tokens grow quadratically $O(T^2)$; enforce KV prefix caching, OAuth scope propagation, idempotency keys, USD circuit breakers, and HITL gates.
