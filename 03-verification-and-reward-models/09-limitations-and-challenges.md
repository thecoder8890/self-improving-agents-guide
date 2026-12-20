# 09 — Limitations & Open Challenges

1. **Reward Hacking / Goodhart's Law:** When a generator or Best-of-N search heavily optimizes against an imperfect learned RM ($N \gg 100$), it finds adversarial high-scoring responses that are factually wrong.
2. **Correlated Verifier Errors:** Weaver's weak-supervision gains shrink if all weak verifiers share the same base model family or blind spots.
3. **Process Supervision Distribution Shift:** A PRM trained on one generator's errors degrades when scoring trajectories from a much stronger or differently styled generator.
4. **Cost of Auto-Annotation:** Math-Shepherd [8] removes human annotators but requires $K \times N$ Monte Carlo rollouts per training trajectory.
