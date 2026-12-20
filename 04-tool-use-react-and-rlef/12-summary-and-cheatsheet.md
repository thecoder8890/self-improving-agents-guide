# 12 — Summary & Cheatsheet (Module 04)

- **ReAct [9]:** $\hat{\mathcal{A}} = \mathcal{A} \cup \mathcal{L}$ — interleaves `Thought -> Action -> Observation` to ground reasoning and cut hallucination.
- **RLEF [10]:** End-to-end multi-turn RL on execution feedback; public tests give turn-by-turn feedback, **hidden tests** give terminal reward, and **observation tokens are masked (`mask=0`)** from policy gradients.
- **Sandboxing Rule:** Always enforce timeout + process isolation + output truncation outside the LLM.

Next: [Module 05: Constitutional AI & RLAIF](../05-constitutional-ai-and-rlaif/README.md).
