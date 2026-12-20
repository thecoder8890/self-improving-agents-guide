# 04 — Algorithms for Test-Time Compute Scaling

## 1. Algorithm A: Weighted Best-of-N & Self-Consistency

```text
Algorithm 1: Weighted Best-of-N Selection
Input:  prompt x, generator pi, verifier V, sample budget N, temperature tau
Output: selected answer a_star

1.  candidates <- []
2.  for i = 1 to N do
3.      y_i <- pi.sample(x, temperature=tau)
4.      a_i <- extract_answer(y_i)
5.      s_i <- V.score(x, y_i)          # s_i = 1.0 for pure Self-Consistency
6.      candidates.append((a_i, s_i, y_i))
7.  scores_by_answer <- defaultdict(0.0)
8.  for (a_i, s_i, _) in candidates do
9.      scores_by_answer[a_i] += s_i    # Majority-weighted aggregation
10. return argmax_a scores_by_answer[a]
```

- **Complexity:** $O(N)$ generator calls + $O(N)$ verifier calls (embarrassingly parallel).
- **Edge Case:** If all candidates have distinct un-normalizable free-form answers (e.g., code patches), fall back to pure `argmax_i s_i` rather than answer-key aggregation.

## 2. Algorithm B: PRM-Guided Beam Search [3]

```text
Algorithm 2: PRM Beam Search
Input:  prompt x, generator pi, PRM V_step, budget N, beam width M, max steps S
Output: highest-scoring complete trajectory

1.  B <- max(1, N // M)                 # Number of active beams
2.  beams <- [prefix = x] * B
3.  for step t = 1 to S do
4.      expansions <- []
5.      for prefix in beams do
6.          if is_complete(prefix) then
7.              expansions.append((prefix, V_step.score(prefix)))
8.          else
9.              for m = 1 to M do
10.                 cand <- prefix + pi.sample_next_step(prefix)
11.                 expansions.append((cand, V_step.score(cand)))
12.     beams <- top_B_by_score(expansions, B)
13.     if all(is_complete(b) for b in beams) then break
14. return argmax_{b in beams} V_step.score(b)
```

- **Failure Mode:** If the PRM over-scores verbose or repetitive reasoning steps (step-level reward hacking), beam search collapses all $B$ beams onto near-identical flawed prefixes. Mitigation: inject diversity penalties or deduplicate prefixes before selecting top-$B$.

## 3. Algorithm C: Compute-Optimal Difficulty Router

1. Estimate problem difficulty $d(x) \in \{\text{easy}, \text{medium}, \text{hard}\}$ (e.g., via 2-sample agreement or a lightweight classifier).
2. Route:
   - `easy` $\to$ Sequential revision with small $N$ (low latency).
   - `medium` $\to$ Weighted Best-of-N with moderate $N$.
   - `hard` $\to$ PRM Beam Search or wide repeated sampling with external verifier.
