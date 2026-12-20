# 02 — Detailed Theoretical Explanation

## AlphaCode & AlphaCode 2: Massive Sampling + Filtering + Clustering [23][24]
In competitive programming (Codeforces), passing only 1–2 public example tests is easy to fake or overfit. AlphaCode solved this with a 4-stage funnel:
1. **Massive Diverse Sampling:** Sample up to $10^6$ candidate programs per problem across varied temperatures and metadata tags (e.g., language, algorithm tags).
2. **Example Filtering:** Execute candidates against the public sample input/output pairs; typically $>99\%$ are eliminated immediately.
3. **Behavioral Clustering:** Generate additional synthetic test inputs using a trained test-input generator. Execute all surviving programs on those inputs; programs producing identical output vectors form a **behavioral cluster**.
4. **Cluster Selection & Scoring:** AlphaCode selects candidates from the largest clusters (majority behavioral consensus). **AlphaCode 2** (powered by Gemini Pro) upgrades this by training a dedicated **scoring model** that ranks clusters and chooses the best candidate within each top cluster, reaching the **85th percentile** of Codeforces competitors (up from ~54.3% in AlphaCode 1) [24].

## Search-o1: Agentic Search-Enhanced Reasoning [25]
Standard RAG retrieves documents *once* before generation (static retrieve-then-read). That fails on multi-hop research questions where you do not even know the second entity to search until you solve the first hop.
**Search-o1** equips a Large Reasoning Model with:
1. **Special Query Tokens:** `<|begin_search_query|> ... <|end_search_query|>` emitted dynamically mid-CoT whenever uncertainty arises.
2. **External Search Execution:** Halts decoding, runs search, fetches top-$k$ documents.
3. **Reason-in-Documents (RiD) Module:** Instead of dumping 10,000 tokens of raw web text into the main reasoning trace (which causes context distraction and reasoning collapse), RiD analyzes the documents in light of the query + partial CoT and produces a compact, grounded summary injected between `<|begin_search_result|> ... <|end_search_result|>`.
