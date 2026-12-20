# LLM API Fundamentals & Tool Schemas

## 1. Anatomy of an Agentic Tool Call

Modern LLM APIs expose structured function calling (tool use) via JSON Schema. Instead of scraping brittle regexes from free-form prose, the model emits a typed tool invocation:

```json
{
  "tool_name": "run_python",
  "arguments": {
    "code": "print(sum(i * i for i in range(1, 11)))",
    "timeout_sec": 2.0
  }
}
```

The host runtime validates the schema, executes the tool in an isolated sandbox, and appends the serialized `Observation` back into the conversation history.

```mermaid
sequenceDiagram
    participant U as User / Task
    participant A as Agent Runtime
    participant M as LLM Provider
    participant T as Sandboxed Tool
    U->>A: Submit problem prompt
    A->>M: Messages + Tool JSON Schemas
    M-->>A: Thought + ToolCall(name, args)
    A->>T: Validate schema & execute
    T-->>A: Observation (stdout / stderr / exit_code)
    A->>M: Append Observation
    M-->>A: Final Verified Answer
    A-->>U: Return result + trace
```

## 2. Offline-First Mock Provider Pattern

All code labs and notebooks in this repository accept any `LLMProvider` implementation. By default, they ship with a **deterministic mock provider** so you can run, test, and step through every algorithm (ReAct, Best-of-N, PRM, STaR, GRPO, AlphaEvolve, MemGPT) with zero API spend and 100% reproducibility:

```python
from dataclasses import dataclass


@dataclass
class MockLLMProvider:
    responses: list[str]
    _idx: int = 0

    def generate(self, prompt: str, temperature: float = 0.0) -> str:
        if self._idx >= len(self.responses):
            return self.responses[-1]
        out = self.responses[self._idx]
        self._idx += 1
        return out
```

## 3. Token Budgeting & Cost Accounting

Every production and research agent tracks four telemetry counters per task:
1. `prompt_tokens` (input + accumulated history/observations)
2. `completion_tokens` (reasoning + tool calls + final answer)
3. `tool_calls` (count, latency, error rate)
4. `wall_clock_ms` (end-to-end latency)

Total monetary cost per task:

$$\text{Cost} = \frac{N_{\text{in}}}{10^6} \cdot c_{\text{in}} + \frac{N_{\text{out}}}{10^6} \cdot c_{\text{out}}$$

Tracking **cost per solved task** (total spend divided by verified successes) rather than raw accuracy alone is central to both **Snell et al.** [3] and **GDPval** [33].

---
Ready for [Module 01: Agentic AI Foundations](../01-agentic-ai-foundations/README.md)!
