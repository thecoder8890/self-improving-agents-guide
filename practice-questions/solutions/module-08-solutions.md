# Worked Solutions — Module 08: Train-Time RL Scaling (GRPO & DAPO)

GRPO [18] removes the critic via group-relative advantage $\hat{A}_i = (r_i - \mu_G)/(\sigma_G + \delta)$. DAPO [19] adds Clip-Higher, Dynamic Sampling, Token-Level Policy Gradient Loss, and Overlong Reward Shaping.

For the consolidated cross-module reference, see [Master Solutions Guide](./master-solutions-guide.md).
