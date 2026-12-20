# 09 — Limitations & Open Challenges

1. **No Negative Gradients:** STaR never explicitly penalizes high-probability wrong reasoning paths.
2. **False-Positive Leakage:** Easy guessing domains (yes/no, 4-way MCQ) allow flawed rationales into `D_good`.
3. **Plateau & Mode Collapse:** Repeated self-training without fresh exploration narrows output diversity over iterations.
