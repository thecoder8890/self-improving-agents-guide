# 04 — STaR Algorithm [17]

```text
Algorithm 1: Self-Taught Reasoner (STaR)
Input:  base LLM M_0, dataset D = {(x_i, y*_i)}, few-shot prompts P, iterations N
Output: improved reasoning model M_N

1.  M <- M_0
2.  for iter n = 1 to N do
3.      D_good <- []
4.      for (x_i, y*_i) in D do
5.          (r_i, y_hat_i) <- M.generate(P, x_i)
6.          if y_hat_i == y*_i then
7.              D_good.append((x_i, r_i, y*_i))
8.          else
9.              # Rationalization: provide ground-truth answer as hint
10.             (r_rat, y_rat) <- M.generate(P_hint, x_i, hint=y*_i)
11.             if y_rat == y*_i then
12.                 D_good.append((x_i, r_rat, y*_i))   # Strip hint before SFT!
13.     M <- fine_tune_SFT(M_0, D_good)                 # Always re-init from M_0
14. return M
```

## Edge Cases & Failure Modes
- **Spurious Rationales:** On binary/multiple-choice questions (e.g., 50% random guess), filtering by final answer alone admits broken rationales that guessed lucky. Mitigation: filter rationales with a PRM or require multi-sample consistency.
- **Hint Leakage:** If the rationalization prompt's hint phrasing leaks into `r_rat` (e.g., *"Since the answer is B..."*), the fine-tuned model learns to cheat rather than reason.
