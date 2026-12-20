# 03 — Mathematical Foundations

## 1. KV-Cache Memory Footprint
For a Transformer with $L$ layers, $H_{\text{kv}}$ key-value heads (GQA), head dimension $d_h$, precision $b$ bytes (e.g., $b = 2$ for FP16/BF16), and sequence length $N$:

$$\text{Mem}_{\text{KV}}(N) = 2 \cdot L \cdot H_{\text{kv}} \cdot d_h \cdot b \cdot N$$

- **Numerical Example (Llama-3-8B-like):** $L = 32$, $H_{\text{kv}} = 8$, $d_h = 128$, $b = 2$ bytes $\implies 2 \times 32 \times 8 \times 128 \times 2 = 131{,}072$ bytes/token ($128\text{ KB/token}$).
  - For $N = 100{,}000$ tokens: $\text{Mem}_{\text{KV}} \approx 12.8\text{ GB}$ per corpus!
  - With a **Cartridge** of $M = 2{,}048$ tokens ($48.8\times$ compression): $\text{Mem}_{\text{KV}} \approx 262\text{ MB}$ [29].

## 2. Cartridges Context Distillation Objective [29]
Given a frozen base model $\pi$ and a corpus $C$, optimize Cartridge KV tensors $\mathbf{Z} \in \mathbb{R}^{L \times 2 \times M \times H_{\text{kv}} \times d_h}$ over self-study queries $(q, y) \sim \mathcal{D}_{\text{self-study}}(C)$:

$$\mathcal{L}_{\text{Cartridge}}(\mathbf{Z}) = \mathbb{E}_{(q, y)} \Big[ D_{\text{KL}}\!\big(\pi(\cdot \mid C, q, y_{<t}) \,\|\, \pi(\cdot \mid \mathbf{Z}, q, y_{<t})\big) \Big]$$

## 3. CacheBlend Selective Recomputation (HKVD) [31]
Let $\mathbf{K}_i^{\text{iso}}, \mathbf{V}_i^{\text{iso}}$ be the isolated pre-computed KV cache for token $i$, and $\mathbf{K}_i^{\text{full}}, \mathbf{V}_i^{\text{full}}$ be its true cross-chunk KV cache. CacheBlend measures Layer-1 KV deviation:

$$\Delta_i = \big\| \mathbf{V}_i^{\text{full}} - \mathbf{V}_i^{\text{iso}} \big\|_2$$

It selects the top-$r\%$ tokens with largest $\Delta_i$ (e.g., $r = 15\%$) and recomputes their KV states across all deeper layers $l = 2, \dots, L$, reducing prefill FLOPs by roughly $(1 - r) \approx 85\%$.
