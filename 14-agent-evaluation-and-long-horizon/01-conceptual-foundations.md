# 01 — Conceptual Foundations: Evaluating Long-Horizon Agents

## Beginner-Friendly Introduction
If an agent scores 95% on a single-turn math quiz, can it independently complete a 4-hour engineering ticket or draft an investment memo? Usually not. Real agentic work involves **compounding errors over long horizons**, **ambiguous specifications**, **live external environments**, and **economic cost/latency trade-offs**.

Three landmark 2025 evaluation frameworks from Lecture 17 redefine how we measure agents:
1. **METR Task-Completion Time Horizon [32]:** Measures an agent by the *human completion time* (in minutes/hours) of tasks it can finish with 50% reliability—revealing an empirical exponential doubling time of roughly **7 months** from 2019 to 2025.
2. **GDPval (OpenAI) [33]:** Evaluates models on 1,320 real-world, economically valuable tasks spanning 44 occupations across 9 top US GDP sectors (finance, healthcare, law, engineering, manufacturing), graded blindly by experienced industry professionals.
3. **DeepScholar-Bench [34]:** Solves benchmark contamination for Deep Research agents by dynamically generating live tasks from *recently published* arXiv papers and scoring Knowledge Synthesis, Retrieval Quality, and Citation Verifiability.
