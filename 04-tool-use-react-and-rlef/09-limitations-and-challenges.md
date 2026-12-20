# 09 — Limitations & Open Challenges

1. **Reasoning Loops & Empty Observations:** Yao et al. [9] found that 47% of ReAct failures on HotpotQA came from repetitive reasoning loops and 23% from unhelpful search results.
2. **Reward Hacking via Public Tests:** In code RL, if hidden tests are weak or missing, agents learn to special-case public test inputs instead of solving the general algorithm [10].
3. **Sandbox Security & Latency:** Running thousands of untrusted code rollouts in parallel during RLEF training requires fast, airtight container/microVM isolation.
4. **Irreversible External Tools:** Unlike pure code sandboxes, real-world APIs (sending emails, mutating state) cannot simply be rolled back on error.
