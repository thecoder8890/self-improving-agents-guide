# 11 — Interview Questions (Module 05)

## Q1. Walk through the two stages of Constitutional AI and why both are needed.
**Strong Answer:** Stage 1 (SL-CAI) uses critique-and-revision SFT to pull the initial helpful-only policy into a much safer region quickly, providing a strong initialization and diverse safe candidates. Stage 2 (RL-CAI) then uses pairwise AI preference judgments + a Preference Model + PPO to fine-tune the policy along the helpful-harmless Pareto frontier—achieving substantially better harmlessness without evasive refusals [11].

## Q2. How do you mitigate biases (position, verbosity, self-preference) in RLAIF judges?
**Strong Answer:** Swap `(A, B)` order and average probabilities; enforce length-neutral rubrics; ensemble across multiple constitutional principles and distinct judge model families; and periodically audit AI preferences against a small gold human-labeled validation set.

## Q3. When would you still pay for human RLHF labels instead of pure RLAIF?
**Strong Answer:** In high-stakes or novel domains (clinical judgment, subtle legal interpretation, brand tone, culturally sensitive nuance) where the feedback LLM lacks reliable world knowledge or shares blind spots with the policy being trained.

## Q4. Explain the soft Bradley-Terry preference objective.
**Strong Answer:** Rather than forcing hard $0/1$ labels on ambiguous pairs, soft Bradley-Terry trains $\sigma(r_\phi(x, y_A) - r_\phi(x, y_B))$ to match the AI judge's calibrated probability $p_{\text{AI}}$, reducing overconfident updates and improving calibration.

## Q5. How does Constitutional AI connect to self-improving agents in CS329A?
**Strong Answer:** CAI is an early demonstration that an LLM can supply its own **structured supervision signal**—bootstrapping both supervised data (SL-CAI) and reward models (RL-CAI) from explicit specifications rather than human annotations.
