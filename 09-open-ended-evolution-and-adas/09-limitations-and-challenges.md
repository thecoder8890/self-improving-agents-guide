# 09 — Limitations & Challenges

1. **Evaluation Cost Bottleneck:** Evaluating 30 candidate architectures on 500 tasks with 5 LLM calls each requires 75,000 LLM calls. Multi-fidelity screening (evaluate on 20 tasks first, promote top candidates to 500 tasks) is essential in practice.
2. **Goodhart's Law / Validation Overfitting:** Evolved code can exploit formatting artifacts of a validation set rather than true reasoning improvements.
3. **Cost vs. Accuracy Unboundedness:** Without a Pareto frontier (e.g., NSGA-II or cost-penalized fitness), evolution naturally bloats workflows with extra LLM calls.
4. **Security & Code Execution Risk:** Executing LLM-synthesized Python requires air-gapped sandboxes (Docker, gVisor, Firecracker) with zero network access and strict CPU/memory/timeout limits.
