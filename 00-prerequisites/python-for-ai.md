# Python for AI Agents

## 1. Why Software Engineering Discipline Matters in Agentic AI

Unlike single-call LLM scripts, self-improving AI agents run long, branching, stochastic loops over external tools, code sandboxes, and verifiers. Without strict typing, immutable state objects, structured logging, and bounded retries, agentic experiments become impossible to debug or reproduce.

## 2. Core Patterns Used Throughout This Repository

### 2.1 Typed Data Models & Protocols

Use `dataclasses` (or `pydantic`) for structured state and `typing.Protocol` for pluggable LLM backends so every agent can run offline with a deterministic mock model or online with a hosted API.

```python
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Protocol


@dataclass(frozen=True)
class Message:
    role: str  # "system" | "user" | "assistant" | "tool"
    content: str


@dataclass(frozen=True)
class GenerationConfig:
    temperature: float = 0.7
    max_tokens: int = 512
    seed: int | None = 42


class LLMProvider(Protocol):
    def generate(
        self, messages: list[Message], config: GenerationConfig | None = None
    ) -> str: ...
```

### 2.2 Reproducible Randomness & Structured Logging

Every stochastic experiment (Best-of-N, STaR, GRPO simulation, evolutionary search) must seed its random number generator explicitly and emit structured JSON-friendly logs for latency, token usage, and reward traces.

```python
import json
import logging
import random
import time
from typing import Any


def log_event(logger: logging.Logger, event: str, **fields: Any) -> None:
    payload = {"event": event, "ts": round(time.time(), 3), **fields}
    logger.info(json.dumps(payload, sort_keys=True))


rng = random.Random(42)
```

### 2.3 Bounded Retries with Exponential Backoff

Tool executions and model endpoints fail transiently. Wrap external calls in a bounded retry helper that distinguishes retryable errors (timeouts, rate limits) from deterministic logic errors (invalid arguments, syntax errors in generated code).

```python
import time
from collections.abc import Callable
from typing import TypeVar

T = TypeVar("T")


def retry_with_backoff(
    fn: Callable[[], T],
    max_attempts: int = 3,
    base_delay_sec: float = 0.25,
    retryable: tuple[type[Exception], ...] = (TimeoutError, RuntimeError),
) -> T:
    last_err: Exception | None = None
    for attempt in range(1, max_attempts + 1):
        try:
            return fn()
        except retryable as exc:
            last_err = exc
            if attempt == max_attempts:
                break
            time.sleep(base_delay_sec * (2 ** (attempt - 1)))
    assert last_err is not None
    raise last_err
```

### 2.4 Concurrency for Test-Time Compute Scaling

Repeated sampling (Best-of-N) and parallel tree search (SPRINT, AlphaEvolve) are I/O-bound when calling model servers and CPU-bound when running unit-test verifiers:
- Use `asyncio.gather` with `asyncio.Semaphore` for concurrent LLM requests.
- Use `concurrent.futures.ProcessPoolExecutor` with strict per-task timeouts when executing untrusted candidate code in parallel.

## 3. Quick Self-Check

1. Why should `Message` and `GenerationConfig` be immutable (`frozen=True`) inside a tree-search agent like LATS?
2. When should an agent **not** retry a failed tool call?

---
Next: [Transformer Foundations](transformer-foundations.md)
