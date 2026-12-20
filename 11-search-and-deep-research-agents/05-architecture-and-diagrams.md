# 05 — Architecture & Diagrams

## AlphaCode 2 Funnel

```mermaid
flowchart LR
    A["Massive Sampling<br/>(Up to 10^6 Programs)"] --> B["Public Test Filter<br/>(~1% Survive)"]
    B --> C["Execute on Synthetic Inputs<br/>-> Behavioral Clusters"]
    C --> D["Learned Scoring Model<br/>Rank Clusters & Representatives"]
    D --> E["Submit Top-10"]
```

## Search-o1 Agentic Retrieval with Reason-in-Documents

```mermaid
sequenceDiagram
    participant LRM as Reasoning Model
    participant Search as Search Engine
    participant RiD as Reason-in-Documents
    LRM->>LRM: Generate CoT until knowledge gap
    LRM->>Search: Emit <search_query>
    Search-->>RiD: Raw Top-K Web Documents
    RiD->>RiD: Filter noise, extract facts for current hop
    RiD-->>LRM: Inject compact <search_result>
    LRM->>LRM: Resume CoT -> Final Verified Answer
```
