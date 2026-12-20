# 11 — Interview Questions

### Q1: How does ADAS differ from DSPy / prompt optimization and from weight-level RL (GRPO)?
**Strong Answer:** Prompt optimizers tune text templates inside a fixed execution graph; weight-level RL updates model parameters $\theta$ for a fixed inference harness. ADAS searches over the **programmatic control flow** (Python code) wrapping frozen models—discovering new multi-call topologies, verification loops, and aggregation strategies. In production, the three are complementary: evolve the scaffold (ADAS), optimize prompts inside nodes, and RL-tune the underlying weights.

### Q2: Why use MAP-Elites instead of greedy top-1 selection when evolving agent architectures?
**Strong Answer:** Greedy selection collapses diversity onto a single architectural family (premature convergence). MAP-Elites preserves the best solution in each behavioral niche (e.g., low-cost single-pass vs. high-cost debate vs. tool-verified), maintaining stepping stones that can be combined into breakthroughs and giving production teams an explicit cost-accuracy Pareto frontier.

### Q3: How would you prevent an ADAS loop from overfitting to your validation benchmark?
**Strong Answer:** Use a strict 3-way split (search-val, model-selection dev, untouched held-out test), enforce multi-fidelity evaluation with statistical significance checks, add a complexity/cost penalty $\lambda C(a)$ to discourage bloated hacks, and require human or automated static-analysis code review of winning architectures before promotion.
