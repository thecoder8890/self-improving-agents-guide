# 07 — Practical Implementation

See [`examples/search_deep_research_lab.py`](./examples/search_deep_research_lab.py) and [`tests/test_search_deep_research_lab.py`](./tests/test_search_deep_research_lab.py).

## What the Lab Implements
1. **Behavioral Clustering & AlphaCode 2 Scoring:** Filters candidate functions on public tests, clusters survivors by output signatures on synthetic inputs, and ranks clusters via weighted scoring.
2. **Search-o1 Multi-Hop Agent + Reason-in-Documents:** Solves a 2-hop factual question against an offline local knowledge base where documents contain distractor paragraphs, showing how RiD extracts clean facts per hop.

```bash
python3 11-search-and-deep-research-agents/examples/search_deep_research_lab.py
python3 -m unittest discover -s 11-search-and-deep-research-agents/tests -v
```
