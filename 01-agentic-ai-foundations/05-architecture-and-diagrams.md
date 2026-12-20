# 05 — Architecture & Visual Explanations

## 1. Closed-Loop Self-Improving Agent Architecture

```mermaid
flowchart TB
    Task["User Task / Goal (x)"] --> Planner["Reasoning & Planning<br/>(LLM Policy pi_theta)"]
    Planner --> Router{"Action Type?"}
    Router -->|"Tool Call"| Sandbox["Sandboxed Tool Executor<br/>(Code, Search, APIs)"]
    Sandbox -->|"Observation (o_t)"| Memory["Working & Long-Term Memory"]
    Memory --> Planner
    Router -->|"Candidate Answer"| Verifier["Verifier / Evaluator<br/>(Unit Tests, PRM, LLM-Judge)"]
    Verifier -->|"Pass"| Output["Verified Output"]
    Verifier -->|"Fail + Feedback"| Memory
    Verifier -.->|"Verified Trajectories"| Trainer["Offline / Online Self-Improvement<br/>(STaR, GRPO, DAPO, AlphaEvolve)"]
    Trainer -.->|"Updated Weights or Code"| Planner
```

## 2. Execution Sequence Diagram

```mermaid
sequenceDiagram
    participant User
    participant Agent as Agent Controller
    participant LLM as LLM Policy
    participant Tool as Tool Sandbox
    participant Verifier

    User->>Agent: Submit task x
    loop Step t = 1..H
        Agent->>LLM: Context h_t
        LLM-->>Agent: Thought + Action a_t
        alt Tool Call
            Agent->>Tool: Execute a_t (timeout, sandbox)
            Tool-->>Agent: Observation o_t
        else Candidate Final Answer
            Agent->>Verifier: Verify(x, candidate)
            alt Verified
                Verifier-->>Agent: PASS
                Agent-->>User: Return verified answer + trace
            else Rejected
                Verifier-->>Agent: FAIL + diagnostic feedback
            end
        end
    end
```

## 3. Single-Agent vs. Multi-Agent Topology Comparison

```mermaid
flowchart LR
    subgraph Single["Single-Agent Loop"]
        S1["Unified Policy<br/>(Plan + Act + Critique)"] <--> S2["Tools & Verifier"]
    end
    subgraph Multi["Multi-Agent Orchestration"]
        P["Planner Agent"] --> E["Executor / Coder Agent"]
        E --> V["Independent Verifier Agent"]
        V -->|"Pass"| Done["Final Deliverable"]
        V -->|"Critique"| P
    end
```
