# 04 — Algorithms: ReAct & Multi-Turn RLEF

## 1. ReAct Execution Loop

```text
Algorithm 1: ReAct Loop with Tool Execution & Observation Truncation
Input:  prompt x, policy pi, tool_registry T, max_turns K, max_obs_chars M
Output: final_answer, trajectory

1.  ctx <- [SystemPrompt(T.schemas), User(x)]
2.  for turn t = 1 to K do
3.      out <- pi.generate(ctx)
4.      (thought, action) <- parse_react(out)
5.      if action.name == "finish" then
6.          return action.args["answer"], ctx
7.      if action.name not in T then
8.          obs <- f"Error: unknown tool {action.name}"
9.      else
10.         obs <- T[action.name].run_sandboxed(action.args)
11.     obs <- truncate(obs, M)
12.     ctx.append(Assistant(thought, action))
13.     ctx.append(ToolObservation(obs))
14. return None, ctx
```

## 2. Multi-Turn RLEF Training Step [10]

```text
Algorithm 2: Multi-Turn RLEF Rollout & Masked Policy Update
Input:  problem (x, public_tests, hidden_tests), policy pi_theta, ref pi_ref, max_turns T
1.  ctx <- [x]; action_mask <- []; tokens <- []
2.  for turn t = 1 to T do
3.      code_t <- sample(pi_theta, ctx)
4.      append code_t to tokens (mask = 1)
5.      pub_res <- run_in_sandbox(code_t, public_tests)
6.      if pub_res.all_passed then break
7.      feedback <- format_traceback(pub_res)
8.      append feedback to tokens (mask = 0)  # Never compute PG loss on env output!
9.      ctx.append(code_t, feedback)
10. reward <- 1.0 if run_in_sandbox(code_t, hidden_tests).all_passed else 0.0
11. Compute advantages over masked tokens (mask == 1) and update theta via clipped PPO/GRPO.
```

## 3. Edge Cases & Failure Scenarios
- **Public-Test Overfitting (Reward Hacking):** Agent hardcodes `if x == pub_in: return pub_out`. Mitigation: always compute RLEF terminal reward on **hidden** tests held out from the feedback loop [10].
- **Non-Terminating Generated Code:** Infinite `while True` loops hang rollouts. Mitigation: strict subprocess timeout (`timeout=2.0s`) returning a deterministic `TimeoutError` observation.
