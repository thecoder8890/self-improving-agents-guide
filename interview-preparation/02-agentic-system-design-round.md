# 02 — Agentic System Design Interview Round (5 Case Studies)

## Case 1: Autonomous SWE PR-Fixing Agent (CodeMonkeys Pattern)
- **Architecture:** Symbol-graph context ranker $\to$ $K$ parallel sandboxed trajectories (Docker/Firecracker) co-generating patches + reproduction tests $\to$ filter tests that fail on HEAD $\to$ $K \times L$ cross-test pass matrix $\to$ CI suite + human PR review.

## Case 2: Deep Research Agent (Search-o1 + DeepScholar Pattern)
- **Architecture:** Query planner $\to$ parallel web/corpus retrieval $\to$ **Reason-in-Documents (RiD)** distillation per hop to prevent context pollution $\to$ claim-level citation verifier $\to$ structured report with provenance links.

## Case 3: Enterprise FinTech Payment & KYC Agent (Spring Boot + Kafka + MCP)
- **Architecture:** Java Spring Boot API (OAuth/RBAC, idempotency) $\to$ Kafka `agent.tasks.requested` $\to$ Python LangGraph worker (PostgreSQL checkpoints, USD budget cap) $\to$ scoped read-only MCP tools + Weaver multimodal KYC verifier $\to$ mandatory HITL dual-control approval queue for high-risk mutations $\to$ OpenTelemetry immutable audit log.

## Case 4: Low-Latency Multi-Tenant RAG Serving (CacheBlend + Cartridges)
- **Architecture:** Static regulatory manuals mounted as pre-distilled Cartridges; dynamic customer docs served via LMCache/CacheBlend selective HKVD recomputation with strict tenant-ID namespace isolation.

## Case 5: Continuous Agent Evaluation & Release Gate (METR + GDPval)
- **Architecture:** Pre-merge deterministic golden suite (`pass^5 >= 0.95`) $\to$ shadow production replay tracking CPST & P95 latency $\to$ weekly rolling contamination-free live evals + quarterly blind domain-expert grading.
