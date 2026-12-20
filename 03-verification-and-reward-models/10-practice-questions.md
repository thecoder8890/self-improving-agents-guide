# 10 — Practice Questions (Module 03)

> Solutions are stored in [`practice-questions/solutions/module-03-solutions.md`](../practice-questions/solutions/module-03-solutions.md).

## Part A: Multiple-Choice Questions (10)
1. What is the primary failure mode of Outcome Reward Models (ORMs) compared to PRMs?
   - A) ORMs cannot run on GPUs
   - B) ORMs assign positive labels to false-positive trajectories that reach the right answer through flawed reasoning
   - C) ORMs require human labels for every token
   - D) ORMs only work on Python code
2. In Lightman et al. (*Let's Verify Step by Step*) [7], PRM800K contains roughly how many step-level human labels?
   - A) 8,000
   - B) 80,000
   - C) 800,000
   - D) 8,000,000
3. How does Math-Shepherd [8] estimate the quality of intermediate reasoning step $s_i$ without human annotations?
   - A) By measuring token length
   - B) By sampling $N$ Monte Carlo completions from $s_{\le i}$ and checking how often they reach the ground-truth answer $a^*$
   - C) By comparing cosine similarity with Wikipedia
   - D) By running a compiler on natural language
4. What is the difference between Hard Estimation (HE) and Soft Estimation (SE) in Math-Shepherd [8]?
   - A) HE uses binary $\{0,1\}$ (whether *any* rollout succeeds); SE uses the empirical success fraction in $[0,1]$
   - B) HE uses GPT-4; SE uses Llama-2
   - C) HE scores final answers only; SE scores prompts
   - D) There is no difference
5. In Cobbe et al. [6], which generator–verifier pairing performed significantly better?
   - A) Small generator + large verifier
   - B) Large generator + small verifier
   - C) Both performed identically
   - D) Random generator + large verifier
6. What problem does Weaver (*Saad-Falcon et al.*, 2025) [5] solve?
   - A) Pre-training token compression
   - B) Aggregating multiple weak verifiers via weak supervision to shrink the generation-verification gap and distilling them into a compact cross-encoder
   - C) Replacing attention with RNNs
   - D) Generating synthetic images
7. Why is product aggregation ($\prod_i r_i$) or min aggregation ($\min_i r_i$) preferred over arithmetic mean for PRMs?
   - A) It is faster to compute
   - B) A single catastrophic error step ($r_k \approx 0$) properly invalidates the entire solution
   - C) Mean aggregation can exceed 1.0
   - D) Product aggregation ignores step 1
8. Which condition is most critical for a weak-verifier ensemble to outperform its best individual member?
   - A) All verifiers must be identical checkpoints
   - B) Verifier errors should be weakly correlated (diverse failure modes)
   - C) Every verifier must have accuracy $> 0.99$
   - D) Temperature must be 0
9. What is **verifier over-optimization** (reward hacking)?
   - A) Training a verifier for 1 epoch
   - B) Optimizing generator/search so heavily against a proxy RM that proxy score rises while true accuracy drops
   - C) Using unit tests to grade code
   - D) Distilling a 70B verifier to 400M
10. Adding a joint language-modeling objective during ORM training (Cobbe et al. [6]) generally:
    - A) Degrades verification accuracy
    - B) Strictly improves verification accuracy
    - C) Eliminates the need for training data
    - D) Prevents sigmoid output

## Part B: Short-Answer Questions (5)
1. Contrast ORM, PRM, and deterministic execution verifiers across cost, granularity, and resistance to reward hacking.
2. Explain how Math-Shepherd's Soft Estimation relates to a Monte Carlo value function $V^\pi(s)$.
3. Why does Weaver distill its weak-verifier ensemble into a 400M cross-encoder?
4. Give a concrete example of a *false positive* reasoning trace in math or finance.
5. Why can an LLM-as-a-Judge fail even when it is larger than the generator?

## Part C: Mathematical Problems (3)
1. Compare $S_{\text{prod}}$, $S_{\text{min}}$, and $S_{\text{mean}}$ for Solution A $[0.9, 0.9, 0.9, 0.9]$ vs. Solution B $[0.99, 0.99, 0.99, 0.20]$.
2. Three conditionally independent weak verifiers have accuracies $\alpha = [0.80, 0.70, 0.65]$ and prior $P(Y=1)=0.5$. Compute $P(Y=1 \mid v_1=1, v_2=1, v_3=0)$ via log-odds aggregation.
3. For Math-Shepherd Soft Estimation with true step value $v = 0.4$, what is the standard error of $y^{\text{SE}}$ for $N = 8$ vs. $N = 64$ rollouts?

## Part D: Practical Coding Exercises (2)
1. Extend `examples/verifier_lab.py` to simulate **correlated** weak verifiers (where two verifiers copy each other 80% of the time) and measure how ensemble accuracy degrades compared to independent verifiers.
2. Implement a `StepwiseBeamPruner` using `prm_score_min` that prunes 8 partial reasoning beams down to top-2 at each of 3 steps.

## Part E: Research Discussion Question (1)
Can learned Process Reward Models ever fully eliminate reward hacking during large-scale RL training, or must frontier systems always anchor RL in verifiable deterministic rewards (RLVR)?
