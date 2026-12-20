# 01 — Conceptual Foundations: Test-Time Compute Scaling

## 1. Plain-Language Intuition

Suppose a software engineer fails to solve a tricky bug on their first 30-second attempt. You would not conclude they are incapable—you would give them 20 minutes to try multiple hypotheses, run unit tests, and revise their patch. Yet for years, LLMs were evaluated almost exclusively via **pass@1**: one single greedy attempt.

**Test-time compute scaling** treats inference as an active search and optimization process rather than a single forward pass. Without changing a single weight in the neural network, we can spend extra compute at inference time to:
- **Sample in parallel:** Generate $N$ diverse candidate solutions at positive temperature and pick the best one (**Best-of-N** or **Self-Consistency**).
- **Refine sequentially:** Generate a draft, critique or execute it, and iteratively revise the answer (**Sequential Revision**).
- **Search over intermediate steps:** Score partial reasoning steps with a verifier and prune bad branches early (**Beam Search** or **Tree Search**).

## 2. Core Terminology Defined First

- **Coverage (`pass@k`):** The fraction of problems for which *at least one* of $k$ independent samples is correct. Coverage measures the generator's **ceiling** assuming an oracle verifier.
- **Precision (Selection Accuracy):** The fraction of problems where our *actual* verifier or voting rule selects a correct solution from the $k$ candidates.
- **Generation-Verification Gap:** The gap between Coverage (oracle ceiling) and Precision (achieved accuracy). Closing this gap is the central topic of Module 03.
- **FLOPs-Matched Comparison:** Comparing a smaller model with extra test-time compute against a larger pre-trained model with 1 sample under equal total floating-point operations (FLOPs).

## 3. Why Repeated Sampling Works

A 7B–8B model might assign only a $p = 0.05$ probability of generating a valid proof on any single draw. On a single try (`pass@1`), it fails 95% of the time. Over $k = 64$ independent draws, however, the probability of generating at least one valid solution jumps to $1 - (1 - 0.05)^{64} \approx 96.2\%$. In *Large Language Monkeys* [1], Brown et al. showed that scaling DeepSeek-Coder-V2-Instruct on SWE-bench Lite from 1 sample to 250 samples raised coverage from **15.9% to 56%**, surpassing single-sample frontier models at lower cost when an automated verifier is available.
