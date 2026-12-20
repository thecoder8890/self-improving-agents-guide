# 11 — Interview Questions (Module 07)

## Q1. Explain STaR and why rationalization is its key innovation.
**Strong Answer:** STaR iteratively generates CoT traces, keeps correct ones, and fine-tunes $M_0$ on them. On hard problems where initial generation fails, rationalization provides the ground-truth answer as a hint to elicit a valid trace, then strips the hint before training—breaking the cold-start barrier [17].

## Q2. Why is STaR called "positive-only RL," and what is its limitation?
**Strong Answer:** Because it weights correct traces by $1$ and incorrect traces by $0$, matching binary REINFORCE with baseline $0$. Without negative gradients pushing down high-probability errors, STaR cannot directly unlearn tempting misconceptions—which online RL (GRPO/DAPO) fixes.

## Q3. How do you guard against spurious rationales in STaR?
**Strong Answer:** Filter on open-ended verifiable answers rather than binary/MCQ labels; cross-check traces with a PRM or execution verifier; and deduplicate/diversity-filter traces per prompt.

## Q4. Why re-initialize from $M_0$ at each STaR round?
**Strong Answer:** Re-initializing prevents compounding overfitting and distribution collapse on early noisy self-generated traces while preserving base model generality [17].

## Q5. When would you choose RFT/STaR over GRPO in production?
**Strong Answer:** When infrastructure only supports offline SFT (no online RL rollout engine), when stability and simplicity matter most, or as a fast cold-start warm-up before launching online RL.
