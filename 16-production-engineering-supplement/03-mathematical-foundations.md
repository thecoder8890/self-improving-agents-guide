# 03 — Mathematical Foundations

## 1. End-to-End Agent Latency & Tail Budget
For a sequential agent trajectory of $T$ turns where each turn includes LLM inference ($L_{\text{llm}, t}$) and tool execution ($L_{\text{tool}, t}$):

$$L_{\text{total}} = \sum_{t=1}^{T} \big( L_{\text{llm}, t} + L_{\text{tool}, t} \big)$$

If $K$ independent tool calls within a turn are executed in **parallel**, the turn tool latency drops from $\sum_{j=1}^K L_j$ to $\max_{j=1..K} L_j$ (bounded by tail latency $P_{99}$).

## 2. Per-Request Cost Ceiling & Circuit Breaker
Let $c_{\text{in}}$ and $c_{\text{out}}$ be per-token prices. Across $T$ turns with cumulative prompt tokens $N_{\text{in}, t}$ and completion tokens $N_{\text{out}, t}$:

$$\text{Cost}(T) = \sum_{t=1}^{T} \big( c_{\text{in}} N_{\text{in}, t} + c_{\text{out}} N_{\text{out}, t} \big) \le B_{\max}$$

Because prompt context grows roughly linearly with turn $t$ ($N_{\text{in}, t} \approx N_0 + t \cdot \Delta$), total input tokens scale **quadratically** $O(T^2)$ unless KV prefix caching or rolling context summarization is enabled!

- **Numerical Example:** With $N_0 = 2{,}000$, $\Delta = 1{,}000$ tokens/turn, over $T = 20$ turns without caching: $\sum_{t=0}^{19} (2000 + 1000t) = 230{,}000$ input tokens. With 90% KV prefix cache hit discount, effective input cost drops by ~85%.
