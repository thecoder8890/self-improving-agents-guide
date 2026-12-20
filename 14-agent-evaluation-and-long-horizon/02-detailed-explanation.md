# 02 — Detailed Theoretical Explanation

## 1. METR Time-Horizon Methodology [32]
Rather than reporting an arbitrary percentage on a fixed benchmark, METR maps every task $i$ (spanning HCAST, RE-Bench, and SWAA) to its **human baseline duration** $t_i$ (the time a skilled human takes to complete it). For a given AI model, METR fits a logistic curve predicting success probability $P(\text{success} \mid t)$ as a function of $\log t$. The **50% time horizon ($H_{50}$)** is the human duration at which the model succeeds 50% of the time—and $H_{80}$ captures higher-reliability autonomy.

## 2. Reliability (`pass^k`) vs. Capability (`pass@k`)
- **`pass@k`** measures whether *at least 1* of $k$ attempts succeeds—great for offline code search or assisted workflows where a verifier/human picks the winner.
- **`pass^k`** (from $\tau$-bench / reliability testing) measures whether *all $k$* independent trials succeed: $p^k$. If a single-run success rate is $p = 0.80$, then over 5 consecutive customer transactions, reliability is $0.80^5 = 32.8\%$! Production agents require high `pass^k`, not just high `pass@k`.

## 3. GDPval [33] & DeepScholar-Bench [34]
- **GDPval** moves beyond toy coding puzzles to real multi-file artifacts (Excel models, legal briefs, CAD/engineering specs, clinical care plans) scored via pairwise human expert preference against human baselines.
- **DeepScholar-Bench** prevents data contamination by pulling live recent papers and evaluating automated citation faithfulness (do cited papers actually support the claim?) alongside synthesis depth and retrieval recall.
