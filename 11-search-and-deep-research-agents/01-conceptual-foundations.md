# 01 — Conceptual Foundations: Search & Deep Research Agents

## Beginner-Friendly Introduction
When an agent faces a hard problem, two complementary kinds of **search** unlock superhuman reliability:
1. **Search Over Candidate Solutions (AlphaCode / AlphaCode 2 [23][24]):** Generate thousands or millions of diverse programs, discard any that fail public examples, group the survivors by *how they behave on synthetic inputs* (**behavioral clustering**), and submit representatives from the largest / highest-scoring clusters.
2. **Search Over External Knowledge (Search-o1 & Deep Research [25]):** Large Reasoning Models (LRMs like o1/R1) think for thousands of tokens, but if they hit a knowledge gap midway through a derivation, they hallucinate. **Agentic RAG / Search-o1** lets the reasoning model pause its thought stream, emit a structured search query, distill the retrieved documents through a dedicated **Reason-in-Documents** module, and inject only clean, relevant facts back into its active reasoning chain.

## Key Terminology
- **Behavioral Clustering:** Grouping candidate programs that produce identical outputs on a suite of generated test inputs—semantic equivalence without comparing raw syntax.
- **Agentic Search-in-the-Loop:** Allowing the reasoning policy itself to decide *when* to search, *what* to query, and *when* it has enough evidence to conclude.
- **Reason-in-Documents (RiD):** A secondary reasoning/distillation pass in Search-o1 [25] that reads raw retrieved web pages conditioned on the current reasoning step and returns concise, contradiction-checked findings so raw HTML/snippet noise does not pollute the main CoT.
