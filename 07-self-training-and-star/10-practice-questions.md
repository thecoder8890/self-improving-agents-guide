# 10 — Practice Questions (Module 07)

> Solutions are stored in [`practice-questions/solutions/module-07-solutions.md`](../practice-questions/solutions/module-07-solutions.md).

## Part A: Multiple-Choice Questions (10)
1. What is **rationalization** in STaR [17]?
   - A) Compressing model weights
   - B) Providing the ground-truth answer as a hint on failed problems so the model generates a step-by-step rationale backwards, then stripping the hint before SFT
   - C) Discarding all failed problems permanently
   - D) Adding a KL penalty
2. Why does STaR fine-tune from the original base model $M_0$ at each outer iteration?
   - A) To avoid catastrophic overfitting to earlier narrow self-generated datasets
   - B) Because $M_n$ cannot be saved to disk
   - C) To increase latency
   - D) To disable Chain-of-Thought
3. Mathematically, STaR's filtered SFT objective is equivalent to:
   - A) Unsupervised clustering
   - B) Binary-reward REINFORCE with baseline $b = 0$ (positive-only RL)
   - C) Exact second-order Newton optimization
   - D) Contrastive image learning
4. Why is STaR more vulnerable to spurious rationales on binary classification tasks than on open-ended math?
   - A) Binary tasks have 50% random guess accuracy, letting wrong rationales pass outcome filtering
   - B) Binary tasks have longer prompts
   - C) Math answers cannot be verified
   - D) SFT cannot run on binary labels
5. What critical failure happens if rationalization hints are *not* stripped before SFT?
   - A) Training fails to compile
   - B) The model learns to rely on hints unavailable at test time (hint leakage)
   - C) Accuracy reaches 100%
   - D) Entropy doubles
6. What key capability does GRPO/DAPO add that STaR lacks?
   - A) Negative advantage gradients that actively suppress incorrect reasoning trajectories
   - B) Tokenization
   - C) Prompting
   - D) Evaluation metrics
7. In rejection sampling fine-tuning (RFT) with $K$ samples per prompt, increasing $K$ primarily improves:
   - A) Coverage of solved problems entering the training set
   - B) Inference speed at test time
   - C) Pre-training corpus size
   - D) Context window length
8. What happens if STaR is run without rationalization on a hard dataset where `pass@1 = 0.01`?
   - A) Very few problems enter `D_good`, stalling bootstrapping
   - B) It converges immediately in 1 epoch
   - C) It becomes identical to PPO
   - D) It removes all hallucinations
9. How can you filter out spurious rationales during STaR?
   - A) Use a Process Reward Model (PRM) or step-level verifier in addition to final-answer matching
   - B) Increase learning rate 100x
   - C) Set temperature to 0
   - D) Remove all math symbols
10. In modern reasoning pipelines, STaR / rejection sampling is commonly used as:
    - A) A replacement for pre-training
    - B) A cold-start SFT stage prior to online RL (GRPO/DAPO)
    - C) A hardware compiler
    - D) A KV-cache evictor

## Part B: Short-Answer Questions (5)
1. Walk through one full iteration of STaR [17].
2. Why does STaR re-initialize from $M_0$ instead of continuing from $M_{n-1}$?
3. Explain the exact mathematical relationship between STaR and REINFORCE.
4. Give an example of hint leakage during rationalization and how to prevent it.
5. Compare STaR (filtered SFT) against online RL (GRPO) on credit assignment and sample efficiency.

## Part C: Mathematical Problems (3)
1. On a 200-problem dataset, $M_0$ solves 20% directly; rationalization succeeds on 40% of failures. How many training traces enter `D_good` with vs. without rationalization?
2. On a 4-option MCQ dataset, a model has true reasoning accuracy $0.30$ and guesses uniformly among remaining options when it fails. What fraction of outcome-filtered "correct" traces are actually **spurious lucky guesses**?
3. Show algebraically why setting baseline $b = 0$ in REINFORCE with binary reward $R \in \{0, 1\}$ zeroes out all failed trajectories.

## Part D: Practical Coding Exercises (2)
1. Extend `examples/star_bootstrap_lab.py` to inject a 15% spurious-rationale noise rate and measure its effect on final accuracy.
2. Add multi-sample rejection sampling ($K = 4$ draws per problem before rationalization) and compare training-set yield.

## Part E: Research Discussion Question (1)
Under what conditions is simple rejection sampling fine-tuning (STaR/RFT) preferable to online RL (GRPO/DAPO) in an industry engineering team with limited GPU infrastructure?
