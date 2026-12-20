# 04 — Algorithms

## Algorithm 1: AlphaCode 2 Behavioral Clustering & Reranking
```text
Input: Problem x, public tests T_pub, synthetic inputs U, budget N, max_submissions K
1. Sample N candidate programs P = {p_1, ..., p_N}
2. Filter: S = {p in P : passes(p, T_pub)}
3. Execute each p in S on U to obtain behavioral signature phi(p)
4. Group S into clusters C_1, ..., C_M by identical phi(p)
5. Score each cluster S(C_k) = sum_{p in C_k} exp(beta * s_psi(p))
6. Return top-K clusters' highest-scoring representatives
```

## Algorithm 2: Search-o1 Dynamic Retrieval with Reason-in-Documents
```text
Input: Query x, max_hops H, search engine R, reasoner M
context <- [x]
For hop = 1 to H:
    out <- M.generate_until_stop(context, stop="</search_query>")
    context.append(out)
    If "<search_query>" not in out:
        return ExtractFinalAnswer(out)
    q <- ExtractQuery(out)
    docs <- R.search(q, top_k=5)
    distilled <- M.reason_in_documents(query=q, partial_cot=context, docs=docs)
    context.append(f"<search_result>{distilled}</search_result>")
Return M.generate_final(context)
```
