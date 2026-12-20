# 12 — Summary & Cheatsheet (Module 01)

## Core Formulae
- **Trajectory Probability:** $P_{\pi_\theta}(\tau \mid x) = \prod_{t=1}^{T} \pi_\theta(a_t \mid h_t)\, P_{\text{env}}(o_t \mid h_t, a_t)$
- **Compute-Adjusted Utility:** $U(\pi_\theta, \mathcal{B}) = \mathbb{E}[R_{\text{task}}(x, \tau) - \lambda C(\tau)]$
- **Open-Loop Horizon Decay:** $P(\text{success}_{\text{open}}) = p^H$
- **Single-Retry Verified Horizon:** $p_{\text{eff}} = p(1 + d(1-p))$, $P(\text{success}_{\text{closed}}) = p_{\text{eff}}^H$

## Key Mental Models
- **Chatbot** = open-loop single pass. **Workflow** = static graph with LLM nodes. **Agent** = dynamic closed-loop policy over tools + verifiers.
- **Self-Improvement = Feedback Loop:** Objective + Grounded Feedback + Adaptation Mechanism (inference search, memory write, RL weight update, or code mutation).
- **Engineering Golden Rule:** Keep circuit breakers (`max_steps`, `token_budget`, cycle detection, sandboxed tools, HITL gates) strictly **outside** the LLM.

## Next Module
Continue to [Module 02: Test-Time Compute Scaling](../02-test-time-compute-scaling/README.md).
