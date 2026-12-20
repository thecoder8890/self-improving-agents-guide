# 09 — Limitations & Challenges

1. **Benchmark Contamination:** Static public datasets inevitably leak into pre-training/post-training corpora; live rolling benchmarks (like DeepScholar-Bench) and private holdouts are mandatory.
2. **Eval-to-Reality Gap (Messiness):** Lab benchmarks often have clean specifications and clear grading rubrics; real workplace tasks require clarifying ambiguity, coordinating across teams, and handling partial observability.
3. **LLM-as-Judge Bias:** Pairwise LLM judges exhibit position bias, verbosity bias, and self-preference bias—requiring calibration against human expert panels (as in GDPval).
