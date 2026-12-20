# 06 — Research Context & Course Synthesis

Lecture 1 (*Course Overview*, Sep 22, 2025) introduces the organizing thesis of Stanford CS329A rather than assigning standalone research papers. Below is an original synthesis mapping Lecture 1's core questions to the primary literature studied across Modules 02–15.

## 1. Core Research Questions Framed by CS329A

1. **Inference vs. Pre-Training Trade-Off:** When is spending $N\times$ more compute at test time strictly more effective than training a larger base model? *(Addressed by Brown et al. [1] and Snell et al. [3] in Module 02.)*
2. **Closing the Generation-Verification Gap:** Generating a correct solution in $N$ tries is often far easier than *identifying* which candidate is correct. How do we build verifiers that scale reliably? *(Addressed by Cobbe et al. [6], Lightman et al. [7], Wang et al. [8], and Saad-Falcon et al. [5] in Module 03.)*
3. **Grounding in Execution & AI Feedback:** How can agents learn from compilers, tools, and constitutional critiques without prohibitively expensive human annotation? *(Addressed by Yao et al. [9], Gehring et al. [10], and Bai et al. [11] in Modules 04–05.)*
4. **Long-Horizon Planning & Train-Time RL:** How do we credit intermediate decisions across multi-step trajectories and prevent RL entropy collapse at scale? *(Addressed by Goldie et al. [12], Zhou et al. [13], Zelikman et al. [17], Shao et al. [18], and Yu et al. [19] in Modules 06–08.)*
5. **Open-Ended Self-Improvement:** Can an agent design better agent architectures, conduct scientific experiments, or evolve faster production algorithms than human experts? *(Addressed by Hu et al. [20], Lu et al. [21], and Novikov et al. [22] in Modules 09–10.)*
6. **Memory, Software Engineering & Economic Evaluation:** How do agents sustain competence over long contexts and multi-hour real-world economic tasks? *(Addressed by Brown et al. [26], Packer et al. [30], Eyuboglu et al. [29], METR [32], and Patwardhan et al. [33] in Modules 12–14.)*

## 2. Critical Discussion Questions

- Under what conditions does self-improvement plateau or suffer from **model collapse** when training on self-generated data?
- Why are domains with **asymmetric verification** (hard to generate, easy/deterministic to verify—like math proofs, code, and GPU kernels) the first frontier for self-improving agents?
