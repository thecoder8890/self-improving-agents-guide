# 02 — Detailed Theoretical Explanation

## CodeMonkeys: Serial vs. Parallel Scaling for SWE-bench [26]
When solving a GitHub issue, an agent can spend compute in two orthogonal directions:
- **Serial Compute (Depth):** Letting a single agent run more edit-test-debug turns on the same trajectory.
- **Parallel Compute (Width):** Launching $K$ independent agent trajectories from scratch (often with different file contexts or temperatures).

**CodeMonkeys** combines both:
1. **Context Identification:** Ranks relevant repository files before editing so trajectories start with focused context.
2. **Co-Generation of Edits + Tests:** Each trajectory uses an iterative **testing state machine** to produce both a candidate patch $e_i$ and a reproduction unit test $t_i$ (verified to fail on the unpatched repo and pass on $e_i$).
3. **Cross-Testing Selection Matrix:** Evaluate every candidate patch $e_i$ against every generated test $t_j$, producing a binary matrix $M_{ij} \in \{0, 1\}$. Voting / majority-weighted selection over $M$ picks the patch that satisfies the broadest consensus of independent tests—dramatically lifting SWE-bench Verified resolution rates [26].

## KernelBench: Evaluating GPU Kernel Agents [27]
KernelBench comprises 250 PyTorch tasks across 3 levels (Level 1: single operators like conv/matmul; Level 2: fused operator sequences; Level 3: full model architectures). Agents iteratively write CUDA/Triton kernels, compile them, check numerical equivalence against PyTorch, and profile runtime latency.

## Agent-System Interfaces (Wei et al. [28])
Treating the LLM as an **optimizer** interacting with a software system through an explicit Agent-System Interface (ASI)—providing structured observation summaries, targeted action primitives, and iterative feedback—systematically improves optimization convergence across code and system-tuning benchmarks.
