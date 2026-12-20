# 04 — Algorithms

## Algorithm: Neuro-Symbolic Tactic Search with Formal Verifier
```text
Input: Initial goal state s_0, neural tactic policy pi_theta, formal verifier Kernel, budget B
Queue Q <- PriorityQueue([(0.0, s_0, [])])
For step = 1 to B:
    if Q is empty: return FAIL
    score, state, proof <- Q.pop_max()
    tactics <- pi_theta.sample_top_k(state, k=8)
    For t in tactics:
        status, next_state <- Kernel.apply(state, t)
        If status == QED:
            return SUCCESS(proof + [t])
        If status == VALID:
            Q.push((score + log_prob(t) - penalty(next_state), next_state, proof + [t]))
return TIMEOUT
```
