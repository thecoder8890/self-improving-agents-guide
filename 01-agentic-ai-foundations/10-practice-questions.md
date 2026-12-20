# 10 — Practice Questions (Module 01)

> Solutions are stored separately in [`practice-questions/solutions/module-01-solutions.md`](../practice-questions/solutions/module-01-solutions.md).

## Part A: Multiple-Choice Questions (10)

1. What fundamentally distinguishes an autonomous AI agent from a deterministic agentic workflow?
   - A) Using a larger transformer model
   - B) Dynamic, model-driven control flow and adaptive replanning based on environment observations
   - C) Calling at least one REST API
   - D) Using temperature $> 0$
2. In the POMDP trajectory probability $P_{\pi_\theta}(\tau \mid x) = \prod_t \pi_\theta(a_t \mid h_t) P_{\text{env}}(o_t \mid h_t, a_t)$, why do environment transition probabilities vanish in policy gradient updates?
   - A) They are always equal to 1
   - B) $\log P_{\text{env}}$ has zero gradient with respect to $\theta$
   - C) LLMs learn $P_{\text{env}}$ during pre-training
   - D) Verifiers cancel them out
3. Which axis of self-improvement modifies model weights permanently?
   - A) Test-time compute scaling
   - B) Episodic memory retrieval
   - C) Train-time RL (STaR, GRPO, DAPO)
   - D) Prompt caching
4. An open-loop agent has per-step accuracy $p = 0.90$ over $H = 5$ independent steps. What is its end-to-end success probability?
   - A) $0.90$
   - B) $0.729$
   - C) $0.59049$
   - D) $0.45$
5. Why should tool execution sandboxes avoid Python's raw `eval()` on LLM-generated expressions?
   - A) `eval()` is too slow for arithmetic
   - B) Arbitrary code execution enables host compromise via prompt injection or hallucinated payloads
   - C) `eval()` does not support floats
   - D) `eval()` breaks JSON serialization
6. Which domain exhibits the strongest **generation-verification asymmetry**?
   - A) Creative poetry writing
   - B) Competitive programming with hidden unit tests
   - C) Subjective brand slogan generation
   - D) Open-ended political debate
7. When is a multi-agent architecture **most** justified over a single-agent loop?
   - A) Always, because more prompts improve accuracy
   - B) When separating generator and critic contexts reduces confirmation bias or enforces distinct tool permissions
   - C) When latency must be minimized at all costs
   - D) When the task is a single-turn FAQ
8. What is the primary purpose of a `(tool_name, args_hash)` cycle detector inside an agent loop?
   - A) Speeding up GPU attention
   - B) Preventing infinite loops where the agent repeats identical failing tool calls
   - C) Compressing KV caches
   - D) Replacing unit tests
9. In compute-adjusted utility $U = \mathbb{E}[R_{\text{task}} - \lambda C(\tau)]$, increasing $\lambda$ prioritizes:
   - A) Maximum accuracy regardless of token budget
   - B) Lower compute cost and latency per task
   - C) Longer reasoning horizons
   - D) Larger batch sizes
10. Which Human-in-the-Loop (HITL) level is most appropriate for an agent that queries read-only logs freely but requires sign-off before executing a database migration?
    - A) Level 1 (Advisory only)
    - B) Level 2 (Sandboxed execution only)
    - C) Level 3 (Policy-gated autonomy)
    - D) Unbounded autonomy

## Part B: Short-Answer Questions (5)

1. Contrast open-loop generation with closed-loop agentic execution using a concrete debugging example.
2. Explain the three temporal axes of self-improvement (within-task, across-task, across-generation) and give one example of each.
3. Why does naive uncached multi-step agent execution incur $O(H^2 L_s^2)$ prefill FLOPs?
4. Define *reward hacking* in one paragraph and explain how a weak verifier can trigger it.
5. List four telemetry metrics every production agent should log per episode.

## Part C: Mathematical Problems (3)

1. **Horizon Reliability:** An agent performs $H = 12$ sequential steps with base step success $p = 0.80$. Compute $P(\text{success}_{\text{open}})$. Then compute $P(\text{success}_{\text{closed}})$ if a per-step verifier with recall $d = 0.85$ triggers up to **1** local retry (also succeeding with probability $p$).
2. **Expected Steps with Retry:** Under the same single-retry model ($p = 0.80, d = 0.85$), derive the expected number of attempts per step and total expected attempts across $H = 12$ steps.
3. **Compute-Adjusted Utility:** Strategy A solves 70% of tasks at \$0.02/task; Strategy B solves 82% of tasks at \$0.10/task. Assuming task success is worth \$1.00 ($\lambda = 1$ in dollar terms), which strategy maximizes $U$, and at what task value $V^*$ do they break even?

## Part D: Practical Coding Exercises (2)

1. Extend `examples/minimal_agent.py` to add a `token_budget` circuit breaker that terminates with status `"BUDGET_EXCEEDED"` if cumulative whitespace-delimited tokens exceed a configurable limit. Add a unit test verifying this behavior.
2. Add a second allow-listed tool `unit_convert(value, from_unit, to_unit)` supporting `km<->mi` and `c<->f`, and write a scripted multi-tool test showing the agent calling both `unit_convert` and `calculator`.

## Part E: Research Discussion Question (1)

Should frontier agent research prioritize **stronger base models** (improving single-step $p$) or **stronger verifiers and search loops** (improving $d$ and recovery)? Frame your answer mathematically using the compounding-horizon equation and discuss where each investment hits diminishing returns.
