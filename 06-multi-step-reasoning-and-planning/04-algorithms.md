# 04 — Planning Algorithms

## 1. LATS MCTS Loop [13]
```text
Algorithm 1: LATS (Simplified)
for iter = 1 to B do
    node <- root
    while not is_leaf(node) do
        node <- argmax_{c in children(node)} UCT(node, c)
    children <- expand_with_env(node, n_samples, reflections)
    for c in children do
        c.value <- evaluate_state(c)
        if is_terminal_success(c) then return c.trajectory
    best_child <- argmax(children, key=value)
    reward <- simulate_rollout(best_child)
    backpropagate(best_child, reward)
    if reward == 0 then
        reflections.add(generate_reflection(best_child))
```

## 2. ADaPT Recursive Controller [15]
```text
Algorithm 2: ADaPT(task, depth, d_max)
1.  success, trace <- execute_flat(task)
2.  if success or depth >= d_max then
3.      return success, trace
4.  subtasks, logic <- planner_decompose(task, trace)   # logic in {"AND", "OR"}
5.  for sub in subtasks do
6.      ok, sub_trace <- ADaPT(sub, depth + 1, d_max)
7.      if logic == "AND" and not ok then return False, trace
8.      if logic == "OR" and ok then return True, sub_trace
9.  return (logic == "AND"), trace
```
