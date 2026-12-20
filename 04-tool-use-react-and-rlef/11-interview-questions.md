# 11 — Interview Questions (Module 04)

## Q1. Compare CoT, Act-Only, and ReAct—and explain ReAct's primary remaining failure mode.
**Strong Answer:** CoT reasons purely in parametric memory (high hallucination); Act-only interacts with the environment without planning or error diagnosis. ReAct interleaves thoughts with grounded tool actions, slashing factual hallucination to near zero [9]. Its primary remaining failure mode is reasoning loops (repeating unproductive queries or actions), mitigated via cycle detection, reflection, or tree search (Module 06).

## Q2. Why does RLEF mask observation tokens during RL training?
**Strong Answer:** In a multi-turn trajectory, tool/compiler outputs are sampled from $P_{\text{env}}$, not from $\pi_\theta$. Including them in $\nabla_\theta \log \pi_\theta$ would train the model to increase or decrease the probability of compiler error strings it does not control, injecting bias and destabilizing policy updates [10].

## Q3. How do you prevent a code-generation RL agent from reward-hacking unit tests?
**Strong Answer:** Separate public feedback tests from hidden evaluation tests [10]; randomize property-based/fuzz test inputs; verify time/memory complexity bounds; and disallow filesystem inspection of test harness files inside the sandbox.

## Q4. Design a production-safe Python execution tool for an AI agent.
**Strong Answer:** Run inside an ephemeral rootless container or microVM (e.g., gVisor/Firecracker) with no network egress, read-only rootfs, strict CPU/memory cgroups, wall-clock timeouts (2–5s), output truncation, and zero host secrets mounted.

## Q5. When does inference-time ReAct suffice vs. when should you invest in RLEF post-training?
**Strong Answer:** Prompted ReAct suffices for low-volume prototyping or when using frontier closed APIs. RLEF post-training pays off when serving high-volume specialized coding/tool workloads where an open-weights model must reliably self-repair in 2–3 turns with minimal token waste.
