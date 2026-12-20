# 11 — Interview Questions

### Q1: You are building an autonomous PR-fixing agent for a 5M-LOC monorepo. How do you verify patches before opening a PR?
**Strong Answer:** Use a CodeMonkeys-style funnel: (1) retrieve focused files via AST/symbol graph + ripgrep, (2) generate $K$ parallel candidate patches + reproduction tests that *must* fail on HEAD and pass on the patch, (3) cross-evaluate all patches against all valid generated tests plus the existing repo CI suite in ephemeral containers, and (4) run static security/lint checks before opening a PR for human review.

### Q2: How do you prevent an LLM kernel-optimization agent from gaming a benchmark like KernelBench?
**Strong Answer:** Enforce randomized input shapes and seeds on held-out checks, verify numerical accuracy against `fp64`/`fp32` references, disable fallback calls to high-level library wrappers inside the kernel body via AST/symbol inspection, and synchronize GPU streams properly (`torch.cuda.synchronize()`) before timing.
