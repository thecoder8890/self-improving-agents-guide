# 03 — Mathematical Foundations

## 1. KernelBench `fast_p` Metric [27]
Given $N$ kernel tasks, for each task $i$, let $\text{correct}_i \in \{0, 1\}$ indicate whether the generated kernel compiles and matches PyTorch reference outputs within numerical tolerance, and let $s_i = \frac{T_{\text{baseline}, i}}{T_{\text{kernel}, i}}$ be its speedup over the baseline. For a speedup threshold $p > 0$:

$$\text{fast}_p = \frac{1}{N} \sum_{i=1}^{N} \mathbb{I}\!\left(\text{correct}_i = 1 \;\land\; s_i > p\right)$$

- **Special Cases:**
  - $\text{fast}_0$: fraction of tasks that are **functionally correct** (any speed).
  - $\text{fast}_1$: fraction of tasks that are **correct AND strictly faster than PyTorch** ($s_i > 1.0$).
  - $\text{fast}_2$: fraction of tasks that are **correct AND $>2\times$ faster**.
- **Numerical Example:** Across $N = 4$ tasks with `(correct, speedup)` = `[(1, 1.4), (1, 0.8), (0, 3.0), (1, 2.5)]`:
  - $\text{fast}_0 = 3/4 = 0.75$ (task 3 is fast but wrong, so excluded).
  - $\text{fast}_1 = 2/4 = 0.50$ (tasks 1 and 4).
  - $\text{fast}_2 = 1/4 = 0.25$ (task 4 only).

## 2. CodeMonkeys Patch-Test Cross-Evaluation Score [26]
Given $K$ candidate patches $\{e_1, \dots, e_K\}$ and $L$ generated reproduction tests $\{t_1, \dots, t_L\}$, let $M_{ij} = \mathbb{I}(e_i \text{ passes } t_j)$. A simple consensus selection score is:

$$\text{Score}(e_i) = \sum_{j=1}^{L} w_j \, M_{ij}$$

where $w_j$ can weight tests that discriminate between patches (e.g., failing on the buggy base commit and passing on at least one candidate).
