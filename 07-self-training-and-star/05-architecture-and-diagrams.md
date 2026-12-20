# 05 — Architecture & Visual Explanations

```mermaid
flowchart TB
    D["Dataset (x_i, y*_i)"] --> Gen["Current Model M_n<br/>Generate (r_i, y_hat_i)"]
    Gen --> Check{"y_hat_i == y*_i ?"}
    Check -->|"Yes"| Keep["Add (x_i, r_i, y*_i)<br/>to Filtered Dataset"]
    Check -->|"No"| Rat["Rationalize with Hint y*_i"]
    Rat -->|"Valid Trace (strip hint)"| Keep
    Keep --> SFT["Fine-Tune Base Model M_0<br/>-> M_{n+1}"]
    SFT -->|"Next Iteration"| Gen
```
