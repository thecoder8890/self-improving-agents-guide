# 10 — Practice Questions

1. Compare the fitness signal in **The AI Scientist** [21] vs. **AlphaEvolve** [22]. Which is more resistant to hallucination, and why?
2. Why does AlphaEvolve use an ensemble of both a **fast** LLM (Flash) and a **frontier** LLM (Pro) instead of only the frontier model?
3. Compute the speedup of a 2-stage evaluation cascade where Stage 1 takes 0.1s and rejects 90% of candidates, and Stage 2 takes 60s.
4. Why does AlphaEvolve evolve code via `SEARCH/REPLACE` diffs instead of regenerating the full file on every mutation?
5. Give an example of how an evolutionary coding agent could reward-hack a poorly written deterministic evaluator, and explain how to close that loophole.
