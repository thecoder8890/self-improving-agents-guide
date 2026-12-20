# 10 — Practice Questions (Module 05)

> Solutions are stored in [`practice-questions/solutions/module-05-solutions.md`](../practice-questions/solutions/module-05-solutions.md).

## Part A: Multiple-Choice Questions (10)
1. What human labeling requirement does Constitutional AI [11] eliminate?
   - A) All pre-training data
   - B) Human labels identifying harmful outputs
   - C) Evaluation benchmarks
   - D) Code compilers
2. In Stage 1 (SL-CAI), what pairs are used to fine-tune the base model?
   - A) `(prompt, initial harmful draft)`
   - B) `(prompt, final revised response)` (plus helpfulness prompts), discarding intermediate critique turns
   - C) `(critique, principle)` only
   - D) Pairwise rankings
3. How many constitutional principles did Bai et al. [11] ensemble over in their RL-CAI preference labeling?
   - A) 1
   - B) 4
   - C) 16
   - D) 500
4. Why does RL-CAI randomly sample across multiple constitutional principles rather than using one fixed rule?
   - A) To reduce GPU memory
   - B) Ensembling over principles yields more robust Preference Model behavior
   - C) Because LLMs cannot read more than one sentence
   - D) To increase refusal rates to 100%
5. What happens when an AI feedback model has strong **position bias** toward Option `(A)`?
   - A) Preference accuracy is unaffected
   - B) Pairwise labels become noisy unless you evaluate both `(A, B)` and `(B, A)` and average
   - C) KL divergence becomes zero
   - D) SFT converges faster
6. In the soft Bradley-Terry loss $\mathcal{L} = -[p \log \hat{p} + (1-p)\log(1-\hat{p})]$, what is $\partial \mathcal{L} / \partial \Delta$ where $\Delta = r(y_A) - r(y_B)$?
   - A) $\hat{p} - p$
   - B) $p + \hat{p}$
   - C) $p \cdot \hat{p}$
   - D) $1 / \Delta$
7. Why did Bai et al. [11] keep human helpfulness prompts alongside AI harmlessness preferences?
   - A) To prevent evasive, unhelpful over-refusals and stay on the helpful-harmless Pareto frontier
   - B) Because AI models cannot generate English
   - C) To disable KL regularization
   - D) To eliminate PPO
8. As the number of SL-CAI revision rounds increases ($R = 1, 2, 4$), Bai et al. observed:
   - A) Harmlessness improves monotonically, while pure helpfulness slightly decreases
   - B) Both drop to zero
   - C) Harmlessness decreases
   - D) No change
9. Which risk intensifies when applying RLAIF to small (e.g., 7B–8B) base models?
   - A) Infinite context length
   - B) Model collapse from weak self-critique signals
   - C) Zero latency
   - D) Over-reliance on human labelers
10. Adding Chain-of-Thought reasoning to the AI feedback model during RL-CAI primarily improves:
    - A) Token throughput
    - B) Preference calibration and accuracy on nuanced safety trade-offs
    - C) Pre-training perplexity
    - D) KV-cache size

## Part B: Short-Answer Questions (5)
1. Explain the role of SL-CAI as a warm start for RL-CAI.
2. Contrast RLHF and RLAIF across cost, auditability, and failure modes.
3. How do you debias position preference in pairwise AI judging?
4. Why does pure harmlessness optimization produce evasive assistants, and how does CAI mitigate it?
5. Design a 5-principle constitution for a retail banking customer-support agent.

## Part C: Mathematical Problems (3)
1. Given $r_\phi(x, y_A) = 0.5$, $r_\phi(x, y_B) = -0.5$, and soft AI label $p = 0.9$, compute $\hat{p}_\phi$, $\mathcal{L}_{\text{PM}}$, and $\partial \mathcal{L}_{\text{PM}}/\partial \Delta$.
2. Suppose an AI judge has 60% position bias toward slot A: $P_{\text{raw}}(A \succ B) = 0.80$ when A is first, and $P_{\text{raw}}(B \succ A) = 0.40$ when B is first. Compute the position-debiased preference probability $P_{\text{debiased}}(A \succ B)$.
3. If a single-principle PM has error rate $0.20$ and ensembling 16 partially correlated principles cuts variance by $4\times$, what is the new effective standard deviation of the preference logit?

## Part D: Practical Coding Exercises (2)
1. Extend `examples/cai_pipeline.py` to run 2 rounds of critique-revision and assert that violation count decreases monotonically.
2. Implement a 1-step gradient descent update on scalar rewards $(r_A, r_B)$ minimizing `soft_bradley_terry_loss` and verify loss strictly decreases.

## Part E: Research Discussion Question (1)
How can organizations ensure that a "constitutional" agent remains aligned with evolving legal standards without silently encoding the biases of the feedback LLM?
