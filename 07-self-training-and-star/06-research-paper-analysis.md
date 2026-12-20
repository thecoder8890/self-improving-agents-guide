# 06 — Research Paper Analysis (Lecture 6 — STaR)

## STaR: Bootstrapping Reasoning With Reasoning — Zelikman et al. (NeurIPS 2022) [17]
- **Problem:** Collecting human-written chain-of-thought rationales is expensive, yet models need rationales to solve complex arithmetic and commonsense QA tasks.
- **Methodology:** Iterative generate $\to$ filter $\to$ rationalize (on failures) $\to$ fine-tune from base model $M_0$.
- **Author-Reported Findings:** On CommonsenseQA, STaR improved GPT-J (6B) far beyond direct answer fine-tuning and matched a $30\times$ larger GPT-3 baseline; on GSM8K and arithmetic, rationalization was essential for bootstrapping hard multi-step problems [17].
