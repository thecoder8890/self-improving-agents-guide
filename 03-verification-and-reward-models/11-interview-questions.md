# 11 — Interview Questions (Module 03)

## Q1. When would you choose an ORM over a PRM, and vice versa?
**Strong Answer:** Use an ORM when you only need cheap final-answer reranking, lack step-level supervision, and operate in low-$N$ regimes where false positives are rare. Use a PRM when guiding multi-step search (beam search, MCTS), when intermediate reasoning validity matters (e.g., math proofs, regulated financial/legal audits), or when scaling Best-of-N where false-positive trajectories otherwise corrupt selection.

## Q2. How does Math-Shepherd avoid human step annotation, and what is its main trade-off?
**Strong Answer:** Math-Shepherd estimates step quality by running $N$ Monte Carlo rollouts from each prefix $s_{\le i}$ to completion and checking whether the final answer matches ground truth $a^*$ (binary HE or fractional SE) [8]. Trade-off: it shifts cost from human labor to offline inference compute ($K \times N$ rollouts) and depends on the completer model's strength (too weak causes false negatives; too strong masks early mistakes).

## Q3. Explain how Weaver shrinks the generation-verification gap without requiring a giant frontier judge at serving time.
**Strong Answer:** Weaver combines multiple diverse weak verifiers using weak supervision to estimate per-verifier reliability without labeled test candidates, producing calibrated ensemble scores that dramatically beat individual verifiers. It then distills those ensemble scores into a compact 400M cross-encoder, achieving strong verification precision at low serving latency and cost [5].

## Q4. How do you detect and mitigate reward hacking in a verifier-guided agent?
**Strong Answer:** Monitor divergence between proxy verifier score and held-out gold/human evaluation as $N$ or RL steps increase; inspect top-scoring failures for length bias or formatting exploits; anchor selection with deterministic checks wherever possible; ensemble diverse verifiers; and apply KL regularization during RL.

## Q5. Why can a small verifier paired with a large generator beat a large verifier paired with a small generator?
**Strong Answer:** Verification cannot create correct solutions that the generator never samples (coverage ceiling). A large generator provides high `pass@k` coverage, and even a compact verifier can exploit coarse error-detection heuristics to filter out broken candidates [6].
