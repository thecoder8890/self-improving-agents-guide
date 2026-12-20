"""Offline lab for Module 04: ReAct multi-turn code repair with sandboxed subprocess execution and RLEF token masking."""

from __future__ import annotations

import subprocess
import sys
from dataclasses import dataclass, field


@dataclass(frozen=True)
class ExecutionResult:
    passed: bool
    feedback: str


class SandboxedPythonRunner:
    """Runs candidate Python code against test assertions in a bounded subprocess."""

    def __init__(self, timeout_sec: float = 2.0, max_output_chars: int = 400) -> None:
        self.timeout_sec = timeout_sec
        self.max_output_chars = max_output_chars

    def evaluate(self, code: str, test_script: str) -> ExecutionResult:
        program = f"{code}\n\n{test_script}\n"
        try:
            proc = subprocess.run(
                [sys.executable, "-I", "-c", program],
                capture_output=True,
                text=True,
                timeout=self.timeout_sec,
                check=False,
            )
        except subprocess.TimeoutExpired:
            return ExecutionResult(False, f"TimeoutError: execution exceeded {self.timeout_sec}s")
        if proc.returncode == 0:
            return ExecutionResult(True, "ALL_TESTS_PASSED")
        err = (proc.stderr or proc.stdout).strip()[: self.max_output_chars]
        return ExecutionResult(False, err)


@dataclass
class EpisodeSegment:
    role: str  # "assistant" | "environment"
    text: str


def build_rlef_loss_mask(segments: list[EpisodeSegment]) -> tuple[list[str], list[int]]:
    """Tokenize (whitespace proxy) and build RLEF action mask: 1 for assistant, 0 for environment."""
    tokens: list[str] = []
    mask: list[int] = []
    for seg in segments:
        seg_tokens = seg.text.split()
        tokens.extend(seg_tokens)
        flag = 1 if seg.role == "assistant" else 0
        mask.extend([flag] * len(seg_tokens))
    return tokens, mask


@dataclass
class RLEFEpisodeResult:
    turns_used: int
    public_passed: bool
    hidden_reward: float
    segments: list[EpisodeSegment] = field(default_factory=list)


class ReActCodeAgent:
    """Simulates a multi-turn ReAct + RLEF code repair episode with public feedback & hidden reward."""

    def __init__(self, scripted_codes: list[str], runner: SandboxedPythonRunner | None = None) -> None:
        self.scripted_codes = scripted_codes
        self.runner = runner or SandboxedPythonRunner()

    def run_episode(
        self, public_tests: str, hidden_tests: str, max_turns: int = 3
    ) -> RLEFEpisodeResult:
        segments: list[EpisodeSegment] = []
        last_code = ""
        public_passed = False

        for turn in range(1, min(max_turns, len(self.scripted_codes)) + 1):
            last_code = self.scripted_codes[turn - 1]
            segments.append(EpisodeSegment("assistant", last_code))
            pub = self.runner.evaluate(last_code, public_tests)
            segments.append(EpisodeSegment("environment", pub.feedback))
            if pub.passed:
                public_passed = True
                break

        hidden = self.runner.evaluate(last_code, hidden_tests)
        reward = 1.0 if hidden.passed else 0.0
        turns_used = sum(1 for s in segments if s.role == "assistant")
        return RLEFEpisodeResult(turns_used, public_passed, reward, segments)


if __name__ == "__main__":
    pub_tests = "assert fib(0) == 0\nassert fib(5) == 5\n"
    hid_tests = "assert fib(0) == 0\nassert fib(1) == 1\nassert fib(10) == 55\n"
    agent = ReActCodeAgent(
        scripted_codes=[
            "def fib(n):\n    return n if n <= 1 else fib(n-1) + fib(n-3)  # bug",
            "def fib(n):\n    a, b = 0, 1\n    for _ in range(n):\n        a, b = b, a + b\n    return a",
        ]
    )
    ep = agent.run_episode(pub_tests, hid_tests, max_turns=3)
    toks, mask = build_rlef_loss_mask(ep.segments)
    print(f"Turns={ep.turns_used} PublicPassed={ep.public_passed} HiddenReward={ep.hidden_reward}")
    print(f"TotalTokens={len(toks)} AssistantMaskedTokens={sum(mask)} EnvZeroTokens={len(mask) - sum(mask)}")
