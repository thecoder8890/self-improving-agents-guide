# Consolidated References

All research-specific claims in this repository cite verified primary sources listed below. Official course readings assigned on the Stanford CS329A Autumn 2025 syllabus (`https://cs329a.stanford.edu/`) are listed first in lecture order, followed by clearly marked supplementary foundational references.

---

## Official Course Resources

- **Stanford CS329A Course Website (Autumn 2025):** https://cs329a.stanford.edu/
- **Stanford Online YouTube Playlist (9 Public Lectures):** https://www.youtube.com/playlist?list=PLangBM27OtEA

---

## Official CS329A Assigned Readings (34 Verified Papers)

### Lecture 2 — Test-Time Compute Scaling

```text
[1] Bradley Brown, Jordan Juravsky, Ryan Ehrlich, Ronald Clark, Quoc V. Le, Christopher Ré, and Azalia Mirhoseini. "Large Language Monkeys: Scaling Inference Compute with Repeated Sampling."
arXiv preprint arXiv:2407.21787, 2024.
https://arxiv.org/abs/2407.21787
```

```text
[2] Jon Saad-Falcon, Adrian Gamarra Lafuente, Shlok Natarajan, Nahum Maru, Hristo Todorov, Etash Guha, E. Kelly Buchanan, Mayee Chen, Neel Guha, Christopher Ré, and Azalia Mirhoseini. "Archon: An Architecture Search Framework for Inference-Time Techniques."
International Conference on Machine Learning (ICML), 2025 (arXiv:2409.15254, 2024).
https://arxiv.org/abs/2409.15254
```

```text
[3] Charlie Snell, Jaehoon Lee, Kelvin Xu, and Aviral Kumar. "Scaling LLM Test-Time Compute Optimally can be More Effective than Scaling Model Parameters."
arXiv preprint arXiv:2408.03314, 2024.
https://arxiv.org/abs/2408.03314
```

```text
[4] Rylan Schaeffer, Joshua Kazdan, John Hughes, Jordan Juravsky, Sara Price, Aengus Lynch, Erik Jones, Robert Kirk, Azalia Mirhoseini, and Sanmi Koyejo. "How Do Large Language Monkeys Get Their Power (Laws)?"
arXiv preprint arXiv:2502.17578, 2025.
https://arxiv.org/abs/2502.17578
```

### Lecture 3 — Robust Verification

```text
[5] Jon Saad-Falcon, E. Kelly Buchanan, Mayee F. Chen, Tzu-Heng Huang, Brendan McLaughlin, Tanvir Bhathal, Shang Zhu, Ben Athiwaratkun, Frederic Sala, Scott Linderman, Azalia Mirhoseini, and Christopher Ré. "Shrinking the Generation-Verification Gap with Weak Verifiers."
Advances in Neural Information Processing Systems (NeurIPS), 2025 (arXiv:2506.18203).
https://arxiv.org/abs/2506.18203
```

```text
[6] Karl Cobbe, Vineet Kosaraju, Mohammad Bavarian, Mark Chen, Heewoo Jun, Lukasz Kaiser, Matthias Plappert, Jerry Tworek, Jacob Hilton, Reiichiro Nakano, Christopher Hesse, and John Schulman. "Training Verifiers to Solve Math Word Problems."
arXiv preprint arXiv:2110.14168, 2021.
https://arxiv.org/abs/2110.14168
```

```text
[7] Hunter Lightman, Vineet Kosaraju, Yura Burda, Harri Edwards, Bowen Baker, Teddy Lee, Jan Leike, John Schulman, Ilya Sutskever, and Karl Cobbe. "Let's Verify Step by Step."
International Conference on Learning Representations (ICLR), 2024 (arXiv:2305.20050, 2023).
https://arxiv.org/abs/2305.20050
```

```text
[8] Peiyi Wang, Lei Li, Zhihong Shao, Runxin Xu, Damai Dai, Yifei Li, Deli Chen, Yu Wu, and Zhifang Sui. "Math-Shepherd: Verify and Reinforce LLMs Step-by-step without Human Annotations."
Annual Meeting of the Association for Computational Linguistics (ACL), 2024 (arXiv:2312.08935, 2023).
https://arxiv.org/abs/2312.08935
```

### Lecture 4 — Learning from Feedback with Tools/Code

```text
[9] Shunyu Yao, Jeffrey Zhao, Dian Yu, Nan Du, Izhak Shafran, Karthik Narasimhan, and Yuan Cao. "ReAct: Synergizing Reasoning and Acting in Language Models."
International Conference on Learning Representations (ICLR), 2023 (arXiv:2210.03629, 2022).
https://arxiv.org/abs/2210.03629
```

```text
[10] Jonas Gehring, Kunhao Zheng, Jade Copet, Vegard Mella, Taco Cohen, and Gabriel Synnaeve. "RLEF: Grounding Code LLMs in Execution Feedback with Reinforcement Learning."
arXiv preprint arXiv:2410.02089, 2024 (revised 2025).
https://arxiv.org/abs/2410.02089
```

```text
[11] Yuntao Bai, Saurav Kadavath, Sandipan Kundu, Amanda Askell, Jackson Kernion, Andy Jones, Anna Chen, Anna Goldie, Azalia Mirhoseini, Cameron McKinnon, Carol Chen, Catherine Olsson, Christopher Olah, Danny Hernandez, Dawn Drain, Deep Ganguli, Dustin Li, Eli Tran-Johnson, Ethan Perez, Jamie Kerr, Jared Mueller, Jeffrey Ladish, Joshua Landau, Kamal Ndousse, Kamile Lukosuite, Liane Lovitt, Michael Sellitto, Nelson Elhage, Nicholas Schiefer, Noemi Mercado, Nova DasSarma, Robert Lasenby, Robin Larson, Sam Ringer, Scott Johnston, Shauna Kravec, Sheer El Showk, Stanislav Fort, Tamera Lanham, Timothy Telleen-Lawton, Tom Conerly, Tom Henighan, Tristan Hume, Samuel R. Bowman, Zac Hatfield-Dodds, Ben Mann, Dario Amodei, Nicholas Joseph, Sam McCandlish, Tom Brown, and Jared Kaplan. "Constitutional AI: Harmlessness from AI Feedback."
arXiv preprint arXiv:2212.08073, 2022.
https://arxiv.org/abs/2212.08073
```

### Lecture 5 — Multi-Step Reasoning / Planning

```text
[12] Anna Goldie, Azalia Mirhoseini, Hao Zhou, Irene Cai, and Christopher D. Manning. "SWiRL: Synthetic Data Generation & Multi-Step RL for Reasoning & Tool Use."
arXiv preprint arXiv:2504.04736, 2025.
https://arxiv.org/abs/2504.04736
```

```text
[13] Andy Zhou, Kai Yan, Michal Shlapentokh-Rothman, Haohan Wang, and Yu-Xiong Wang. "Language Agent Tree Search Unifies Reasoning Acting and Planning in Language Models."
International Conference on Machine Learning (ICML), 2024 (arXiv:2310.04406, 2023).
https://arxiv.org/abs/2310.04406
```

```text
[14] SPRINT Authors. "SPRINT: Enabling Interleaved Planning and Parallelized Execution in Reasoning Models."
arXiv preprint arXiv:2506.05745, 2025.
https://arxiv.org/abs/2506.05745
```

```text
[15] Archiki Prasad, Alexander Koller, Mareike Hartmann, Peter Clark, Ashish Sabharwal, Mohit Bansal, and Tushar Khot. "ADaPT: As-Needed Decomposition and Planning with Language Models."
Findings of the Association for Computational Linguistics: NAACL, 2024 (arXiv:2311.05772, 2023).
https://arxiv.org/abs/2311.05772
```

```text
[16] Yuichi Inoue, Kou Misaki, Yuki Imajuku, So Kuroki, Taishi Nakamura, and Takuya Akiba. "Wider or Deeper? Scaling LLM Inference-Time Compute with Adaptive Branching Tree Search."
Advances in Neural Information Processing Systems (NeurIPS) Spotlight, 2025 (arXiv:2503.04412).
https://arxiv.org/abs/2503.04412
```

### Lecture 6 — Train-Time Scaling / Scaling RL

```text
[17] Eric Zelikman, Yuhuai Wu, Jesse Mu, and Noah D. Goodman. "STaR: Bootstrapping Reasoning With Reasoning."
Advances in Neural Information Processing Systems (NeurIPS), 2022 (arXiv:2203.14465).
https://arxiv.org/abs/2203.14465
```

```text
[18] Zhihong Shao, Peiyi Wang, Qihao Zhu, Runxin Xu, Junxiao Song, Xiao Bi, Haowei Zhang, Mingchuan Zhang, Y. K. Li, Y. Wu, and Daya Guo. "DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language Models."
arXiv preprint arXiv:2402.03300, 2024.
https://arxiv.org/abs/2402.03300
```

```text
[19] Qiying Yu, Zheng Zhang, Ruofei Zhu, Yufeng Yuan, Xiaochen Zuo, Yu Yue, Tiantian Fan, Gaohong Liu, Lingjun Liu, Xin Liu, Haibin Lin, Zhiqi Lin, Bole Ma, Guangming Sheng, Yuxuan Tong, Chi Zhang, Mofan Zhang, Wang Zhang, Hang Zhu, Jinhua Zhu, Jiaze Chen, Jiangjie Chen, Chengyi Wang, Hongli Yu, Weinan Dai, Yuxuan Song, Xiangpeng Wei, Hao Zhou, Jingjing Liu, Wei-Ying Ma, Ya-Qin Zhang, Lin Yan, Mu Qiao, Yonghui Wu, and Mingxuan Wang. "DAPO: An Open-Source LLM Reinforcement Learning System at Scale."
arXiv preprint arXiv:2503.14476, 2025.
https://arxiv.org/abs/2503.14476
```

### Lecture 7 — Open-Ended Evolution of Self-Improving Agents

```text
[20] Shengran Hu, Cong Lu, and Jeff Clune. "Automated Design of Agentic Systems."
International Conference on Learning Representations (ICLR), 2025 (arXiv:2408.08435, 2024).
https://arxiv.org/abs/2408.08435
```

```text
[21] Chris Lu, Cong Lu, Robert Tjarko Lange, Jakob Foerster, Jeff Clune, and David Ha. "The AI Scientist: Towards Fully Automated Open-Ended Scientific Discovery."
arXiv preprint arXiv:2408.06292, 2024.
https://arxiv.org/abs/2408.06292
```

```text
[22] Alexander Novikov, Ngân Vũ, Marvin Eisenberger, Emilien Dupont, Po-Sen Huang, Adam Zsolt Wagner, Sergey Shirobokov, Borislav Kozlovskii, Francisco J. R. Ruiz, Abbas Mehrabian, M. Pawan Kumar, Abigail See, Swarat Chaudhuri, George Holland, Alex Davies, Sebastian Nowozin, Pushmeet Kohli, and Matej Balog. "AlphaEvolve: A coding agent for scientific and algorithmic discovery."
Google DeepMind Technical Report / arXiv:2506.13131, 2025.
https://arxiv.org/abs/2506.13131
```

### Lecture 8 — Self-Improvement with Search & Deep Research Agents

```text
[23] Yujia Li, David Choi, Junyoung Chung, Nate Kushman, Julian Schrittwieser, Rémi Leblond, Tom Eccles, James Keeling, Felix Gimeno, Agustin Dal Lago, Thomas Hubert, Peter Choy, Cyprien de Masson d'Autume, Igor Babuschkin, Xinyun Chen, Po-Sen Huang, Johannes Welbl, Sven Gowal, Alexey Cherepanov, James Molloy, Daniel J. Mankowitz, Esme Sutherland Robson, Pushmeet Kohli, Nando de Freitas, Koray Kavukcuoglu, and Oriol Vinyals. "Competition-Level Code Generation with AlphaCode."
Science, 378(6624):1092–1097, 2022 (arXiv:2203.07814).
https://arxiv.org/abs/2203.07814
```

```text
[24] AlphaCode Team, Google DeepMind (Rémi Leblond et al.). "AlphaCode 2 Technical Report."
Google DeepMind Technical Report, December 2023.
https://storage.googleapis.com/deepmind-media/AlphaCode2/AlphaCode2_Tech_Report.pdf
```

```text
[25] Xiaoxi Li, Guanting Dong, Jiajie Jin, Yuyao Zhang, Yujia Zhou, Yutao Zhu, Peitian Zhang, and Zhicheng Dou. "Search-o1: Agentic Search-Enhanced Large Reasoning Models."
arXiv preprint arXiv:2501.05366, 2025.
https://arxiv.org/abs/2501.05366
```

### Lecture 13 — Agentic Frameworks for Software Engineering

```text
[26] Ryan Ehrlich, Bradley Brown, Jordan Juravsky, Ronald Clark, Christopher Ré, and Azalia Mirhoseini. "CodeMonkeys: Scaling Test-Time Compute for Software Engineering."
arXiv preprint arXiv:2501.14723, 2025.
https://arxiv.org/abs/2501.14723
```

```text
[27] Anne Ouyang, Simon Guo, Simran Arora, Alex L. Zhang, William Hu, Christopher Ré, and Azalia Mirhoseini. "KernelBench: Can LLMs Write Efficient GPU Kernels?"
arXiv preprint arXiv:2502.10517, 2025.
https://arxiv.org/abs/2502.10517
```

```text
[28] Anjiang Wei, Tianran Sun, Yogesh Seenichamy, Hang Song, Anne Ouyang, Azalia Mirhoseini, Ke Wang, and Alex Aiken. "Improving Parallel Program Performance with LLM Optimizers via Agent-System Interfaces."
arXiv preprint arXiv:2410.15625, 2024 (revised 2025).
https://arxiv.org/abs/2410.15625
```

### Lecture 14 — Augmenting Agents with Memory

```text
[29] Sabri Eyuboglu, Ryan Ehrlich, Simran Arora, Neel Guha, Dylan Zinsley, Emily Liu, Will Tennien, Atri Rudra, James Zou, Azalia Mirhoseini, and Christopher Ré. "Cartridges: Lightweight and general-purpose long context representations via self-study."
arXiv preprint arXiv:2506.06266, 2025.
https://arxiv.org/abs/2506.06266
```

```text
[30] Charles Packer, Sarah Wooders, Kevin Lin, Vivian Fang, Shishir G. Patil, Ion Stoica, and Joseph E. Gonzalez. "MemGPT: Towards LLMs as Operating Systems."
arXiv preprint arXiv:2310.08560, 2023 (revised 2024).
https://arxiv.org/abs/2310.08560
```

```text
[31] Jiayi Yao, Hanchen Li, Yuhan Liu, Siddhant Ray, Yihua Cheng, Qizheng Zhang, Kuntai Du, Shan Lu, and Junchen Jiang. "CacheBlend: Fast Large Language Model Serving for RAG with Cached Knowledge Fusion."
EuroSys, 2025 (arXiv:2405.16444, 2024).
https://arxiv.org/abs/2405.16444
```

### Lecture 17 — Agentic Evaluations & Long-Horizon Tasks

```text
[32] Thomas Kwa, Ben West, Joel Becker, Amy Deng, Katharyn Garcia, Max Hasin, Sami Jawhar, Megan Kinniment, Nate Rush, Sydney Von Arx, Ryan Bloom, Thomas Broadley, Haoxing Du, Brian Goodrich, Nikola Jurkovic, Luke Harold Miles, Seraphina Nix, Tao Lin, Neev Parikh, David Rein, Lucas Jun Koba Sato, Hjalmar Wijk, Daniel M. Ziegler, Elizabeth Barnes, and Lawrence Chan (METR). "Measuring AI Ability to Complete Long Tasks."
arXiv preprint arXiv:2503.14499, 2025.
https://arxiv.org/abs/2503.14499
```

```text
[33] Tejal Patwardhan, Rachel Dias, Elizabeth Proehl, Grace Kim, Michele Wang, Olivia Watkins, Simón Posada Fishman, Marwan Aljubeh, Phoebe Thacker, Laurance Fauconnet, Natalie S. Kim, Patrick Chao, Samuel Miserendino, Gaby Raila, Nicholas Joseph, Dane Sherburn, Maddie Mixing, Lilian Weng, and OpenAI Team. "GDPval: Evaluating AI Model Performance on Real-World Economically Valuable Tasks."
arXiv preprint arXiv:2510.04374, 2025.
https://arxiv.org/abs/2510.04374
```

```text
[34] Liana Patel, Negar Arabzadeh, Harshit Gupta, et al. "DeepScholar-Bench: A Live Benchmark and Automated Evaluation for Generative Research Synthesis."
arXiv preprint arXiv:2508.20033, 2025.
https://arxiv.org/abs/2508.20033
```

---

## Supplementary Foundational References (Independent Extensions)

These papers are **not** listed as required readings on the Autumn 2025 CS329A schedule table, but provide essential mathematical and conceptual foundations referenced in prerequisite and comparative sections.

```text
[S1] Ashish Vaswani, Noam Shazeer, Niki Parmar, Jakob Uszkoreit, Llion Jones, Aidan N. Gomez, Łukasz Kaiser, and Illia Polosukhin. "Attention Is All You Need."
Advances in Neural Information Processing Systems (NeurIPS), 2017.
https://arxiv.org/abs/1706.03762
```

```text
[S2] John Schulman, Filip Wolski, Prafulla Dhariwal, Alec Radford, and Oleg Klimov. "Proximal Policy Optimization Algorithms."
arXiv preprint arXiv:1707.06347, 2017.
https://arxiv.org/abs/1707.06347
```

```text
[S3] Jason Wei, Xuezhi Wang, Dale Schuurmans, Maarten Bosma, Brian Ichter, Fei Xia, Ed Chi, Quoc Le, and Denny Zhou. "Chain-of-Thought Prompting Elicits Reasoning in Large Language Models."
Advances in Neural Information Processing Systems (NeurIPS), 2022.
https://arxiv.org/abs/2201.11903
```

```text
[S4] Xuezhi Wang, Jason Wei, Dale Schuurmans, Quoc Le, Ed Chi, Sharan Narang, Aakanksha Chowdhery, and Denny Zhou. "Self-Consistency Improves Chain of Thought Reasoning in Language Models."
International Conference on Learning Representations (ICLR), 2023 (arXiv:2203.11171, 2022).
https://arxiv.org/abs/2203.11171
```

```text
[S5] Noah Shinn, Federico Cassano, Ashwin Gopinath, Karthik Narasimhan, and Shunyu Yao. "Reflexion: Language Agents with Verbal Reinforcement Learning."
Advances in Neural Information Processing Systems (NeurIPS), 2023 (arXiv:2303.11366).
https://arxiv.org/abs/2303.11366
```

```text
[S6] Long Ouyang, Jeff Wu, Xu Jiang, Diogo Almeida, Carroll L. Wainwright, Pamela Mishkin, Chong Zhang, Sandhini Agarwal, Katarina Slama, Alex Ray, John Schulman, Jacob Hilton, Fraser Kelton, Luke Miller, Maddie Simens, Amanda Askell, Peter Welinder, Paul Christiano, Jan Leike, and Ryan Lowe. "Training language models to follow instructions with human feedback."
Advances in Neural Information Processing Systems (NeurIPS), 2022 (arXiv:2203.02155).
https://arxiv.org/abs/2203.02155
```

```text
[S7] Mark Chen et al. "Evaluating Large Language Models Trained on Code."
arXiv preprint arXiv:2107.03374, 2021.
https://arxiv.org/abs/2107.03374
```

```text
[S8] Anthropic. "Model Context Protocol (MCP) Specification."
Open Standard Documentation, 2024–2025.
https://modelcontextprotocol.io/
```
