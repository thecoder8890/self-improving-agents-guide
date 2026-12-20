# 04 — Core Agent Execution Loop Algorithm

## 1. Problem Definition

Given a user task $x$, a policy $\pi_\theta$, a finite tool registry $\mathcal{T}$, a verifier $V$, and resource budgets $(H_{\max}, B_{\text{tokens}})$, execute a bounded perceive–reason–act–verify loop that returns a verified final answer or a structured failure report.

## 2. Pseudocode

```text
Algorithm 1: Bounded Closed-Loop Agent Execution
Input:  task x, policy pi, tools T, verifier V, max_steps H, token_budget B
Output: Result(answer, status, trace, metrics)

1.  history <- [SystemPrompt(T), UserMessage(x)]
2.  tokens_used <- count_tokens(history)
3.  for step t = 1 to H do
4.      if tokens_used >= B then
5.          return Result(None, "BUDGET_EXCEEDED", history, metrics)
6.      response <- pi.generate(history)
7.      tokens_used <- tokens_used + count_tokens(response)
8.      action <- parse_action(response)
9.      if action.type == "FINAL_ANSWER" then
10.         verdict <- V.verify(x, action.content)
11.         if verdict.passed then
12.             return Result(action.content, "SUCCESS", history, metrics)
13.         else
14.             history.append(Observation("Verifier rejected: " + verdict.feedback))
15.             continue
16.     else if action.type == "TOOL_CALL" then
17.         if action.name not in T then
18.             obs <- ErrorObservation("Unknown tool: " + action.name)
19.         else
20.             obs <- T[action.name].execute_safely(action.args)
21.         history.append(Observation(obs))
22.     else
23.         history.append(Observation("Malformed output; follow schema."))
24. return Result(None, "MAX_STEPS_EXCEEDED", history, metrics)
```

## 3. Complexity Analysis

- **LLM Calls:** $O(H)$ sequential calls in the worst case.
- **Attention / Token Cost:** Because the full history $h_t$ grows linearly with step $t$ (average step length $L_s$), naive uncached prefill scales as $O(H^2 L_s^2)$ FLOPs, whereas KV-cached incremental decoding scales as $O(H^2 L_s)$ memory-bandwidth work.
- **Memory:** $O(H \cdot L_s)$ context tokens (motivating virtual memory paging in Module 13).

## 4. Edge Cases & Failure Scenarios

| Failure Mode | Symptom | Mitigation |
|---|---|---|
| **Infinite Retry Loop** | Agent repeats identical failing tool call | Track `(tool_name, args_hash)` cycle detector; inject reflection prompt |
| **Schema Drift** | Model emits prose instead of valid JSON | Strict parser + structured error observation + bounded retries |
| **Context Overflow** | Long tool stdout floods context window | Truncate/summarize observations > $K$ chars; archive full output |
| **False-Positive Verification** | Weak verifier accepts wrong answer | Prefer deterministic/execution verifiers or multi-verifier ensembles |
| **Runaway Cost** | Unbounded sub-calls or token growth | Enforce hard `max_steps` and `token_budget` circuit breakers |
