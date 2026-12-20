# 10 — Practice Questions

1. Why does AlphaCode cluster surviving programs by **outputs on synthetic inputs** rather than by AST/syntax similarity?
2. What key component did AlphaCode 2 add on top of AlphaCode 1's clustering pipeline, and how did it change selection?
3. Why does injecting raw retrieved web pages directly into an o1-style reasoning trace often *degrade* accuracy, and how does Search-o1's **Reason-in-Documents** solve this?
4. Given 3 clusters with sizes `[6, 4, 2]` and mean scores `[0.2, 0.85, 0.5]`, compute $S(C_k) = \sum \exp(2 s_p)$ assuming uniform scores within each cluster. Which cluster wins?
5. When should a Deep Research agent issue **parallel** search queries vs. **sequential** multi-hop queries?
