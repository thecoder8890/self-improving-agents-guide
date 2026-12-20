# 09 — Limitations & Challenges

1. **Non-Determinism in Production Debugging:** Even at temperature 0, floating-point batching and model updates change trajectories—making full prompt/tool/response trace logging essential.
2. **No Silver Bullet for Prompt Injection:** Input classifiers catch naive attacks, so architectural privilege separation (least-privilege tools + HITL gates) is mandatory.
3. **Cost Spikes Under Retries:** Poorly configured retry storms across multi-agent graphs can multiply API bills $10\times$ during upstream degradations.
