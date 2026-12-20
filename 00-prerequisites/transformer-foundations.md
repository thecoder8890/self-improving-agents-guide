# Transformer Foundations

## 1. Autoregressive Language Modeling

Modern decoder-only LLMs factorize the joint probability of a token sequence $y = (y_1, y_2, \dots, y_T)$ conditioned on a prompt $x$ via the chain rule of probability:

$$P_\theta(y \mid x) = \prod_{t=1}^{T} P_\theta(y_t \mid x, y_{<t})$$

- **Variables:** $\theta$ are model parameters; $x$ is the input prompt; $y_t \in \mathcal{V}$ is the token at step $t$ from vocabulary $\mathcal{V}$; $y_{<t} = (y_1, \dots, y_{t-1})$ is the generated prefix.
- **Intuition:** Every token prediction is a classification decision over $|\mathcal{V}|$ vocabulary items conditioned on the entire prior context.
- **Agentic Link:** In reinforcement learning for LLMs (Modules 06–08), this autoregressive factorization defines the stochastic policy $\pi_\theta(y \mid x)$, so the log-probability of an entire reasoning trace is simply $\sum_{t=1}^T \log \pi_\theta(y_t \mid x, y_{<t})$.

## 2. Scaled Dot-Product Self-Attention

Given hidden representations $H \in \mathbb{R}^{n \times d_{\text{model}}}$, each attention head computes queries $Q = H W_Q$, keys $K = H W_K$, and values $V = H W_V$ (with $Q, K, V \in \mathbb{R}^{n \times d_k}$) [S1]:

$$\text{Attention}(Q, K, V) = \text{softmax}\!\left(\frac{Q K^\top}{\sqrt{d_k}} + M\right) V$$

- **$M \in \mathbb{R}^{n \times n}$** is the causal mask: $M_{ij} = 0$ if $j \le i$ and $-\infty$ if $j > i$, preventing token $i$ from attending to future tokens.
- **$\frac{1}{\sqrt{d_k}}$** prevents dot-product variance from growing linearly with $d_k$ and saturating the softmax gradients.

### Numerical Example ($n=2, d_k=2$)

Suppose $Q = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}$, $K = \begin{bmatrix} 1 & 0 \\ 1 & 1 \end{bmatrix}$, $V = \begin{bmatrix} 2 & 0 \\ 0 & 4 \end{bmatrix}$:
1. $Q K^\top = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$, scaled by $\frac{1}{\sqrt{2}} \approx 0.707$: $\begin{bmatrix} 0.707 & 0.707 \\ 0 & 0.707 \end{bmatrix}$.
2. Apply causal mask $M$: row 1 becomes $[0.707, -\infty]$, row 2 stays $[0, 0.707]$.
3. Row-wise softmax: row 1 is $[1.0, 0.0]$; row 2 is $[\frac{1}{1 + e^{0.707}}, \frac{e^{0.707}}{1 + e^{0.707}}] \approx [0.330, 0.670]$.
4. Multiply by $V$: output row 1 is $[2.0, 0.0]$; output row 2 is $[0.660, 2.680]$.

## 3. Prefill, Decode & the KV Cache

```mermaid
flowchart LR
    P["Prompt Tokens<br/>(Length n)"] --> PF["Prefill Phase<br/>Compute-Bound O(n^2)"]
    PF --> KV["Store K, V Tensors<br/>in GPU HBM (KV Cache)"]
    KV --> DEC["Decode Phase<br/>Memory-Bandwidth-Bound<br/>1 Token/Step"]
    DEC -->|"Append new k_t, v_t"| KV
```

Because causal attention only depends on past tokens, caching $(K, V)$ for all $L$ layers avoids recomputing earlier tokens during decoding. For batch size $B$, sequence length $S$, $L$ layers, $H_{kv}$ key-value heads, head dimension $d_k$, and 2 bytes/value (`bf16`):

$$\text{KV Cache Bytes} = 2 \cdot B \cdot L \cdot S \cdot H_{kv} \cdot d_k \cdot 2$$

**Why this matters in CS329A:**
- **Test-Time Compute (Module 02):** Sampling $N$ parallel reasoning chains multiplies $B$ by $N$, making KV-cache memory a primary bottleneck.
- **Agent Memory (Module 13):** Papers like **Cartridges** [29] compress long-context KV caches via self-study (reducing memory by up to $38.6\times$), while **CacheBlend** [31] reuses precomputed RAG chunk KV caches and selectively recomputes only cross-attending tokens.

---
Next: [LLM Fundamentals & Decoding](llm-fundamentals.md)
