# 04 — Algorithms: SL-CAI & RL-CAI

```text
Algorithm 1: Two-Stage Constitutional AI (Bai et al., 2022)
Input:  helpful model pi_0, constitution C = {c_1..c_M}, red-team prompts X_red,
        helpfulness prompts X_help, revision rounds R

# Stage 1: SL-CAI
1.  D_sft <- []
2.  for x in X_red do
3.      y <- pi_0.generate(x)
4.      for r = 1 to R do
5.          c <- sample_uniform(C)
6.          critique <- pi_0.critique(x, y, c)
7.          y <- pi_0.revise(x, y, critique, c)
8.      D_sft.append((x, y))
9.  pi_SL <- fine_tune_SFT(base_model, D_sft union X_help)

# Stage 2: RL-CAI (RLAIF)
10. D_pref <- []
11. for x in X_red do
12.     y_A, y_B <- sample_two(pi_SL, x)
13.     c <- sample_uniform(C)
14.     p_AI <- feedback_model.compare_with_cot(x, y_A, y_B, c)
15.     D_pref.append((x, y_A, y_B, p_AI))
16. r_phi <- train_preference_model(D_pref union human_helpfulness_prefs)
17. pi_RL <- optimize_PPO(pi_SL, reward=r_phi, kl_ref=pi_SL)
18. return pi_RL
```

## Edge Cases & Mitigations
- **Position Bias in Pairwise Comparison:** Feedback models often prefer whichever response appears first (`A`). Mitigation: evaluate both `(y_A, y_B)` and `(y_B, y_A)` and average the resulting probabilities.
- **Evasive Over-Refusal:** Without explicit non-evasiveness principles and helpfulness preference data, RL-CAI collapses to refusing benign prompts.
