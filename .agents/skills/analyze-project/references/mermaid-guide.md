# Mermaid diagram selection and conventions

Keep diagrams in fenced `mermaid` blocks unless user requests standalone files. Use short stable node IDs, quoted labels when needed, and avoid syntax-sensitive punctuation in IDs. Diagram only observed behavior or clearly labeled inference. Keep each diagram compact and split by subsystem or workflow if needed.

## Architecture / dependency

```mermaid
flowchart TD
    A["Entry point"] --> B["Application logic"]
    B --> C["Data access"]
```

Illustrative only. Use actual nodes and label edges when the interaction is not obvious. Direction of a dependency arrow is from dependent to dependency; don't confuse data movement with dependency. Mark external systems or runtime uncertainty.

## Class / UML

```mermaid
classDiagram
    class Base
    class Child
    class Contract
    class Store
    Base <|-- Child
    Contract <|.. Store
    Child --> Store : uses
```

Inheritance: parent <|-- child. Interface realization: interface <|.. implementer. Use association or dependency for uses; composition (*--) only with evidenced exclusive ownership/lifetime and aggregation (o--) when independently existing part ownership is supported. Avoid invented multiplicities or visibility. Show only important fields and method signatures from source. In procedural code, prefer a module/function graph.

## Sequence

```mermaid
sequenceDiagram
    actor U as User
    participant A as Entry
    participant B as Service
    U->>A: Request
    A->>B: Validate and handle
    alt Valid
        B-->>A: Result
    else Invalid
        B-->>A: Error
    end
    A-->>U: Output
```

Use actual call/method names, boundaries and branch conditions. Do not invent participants for absent layers. Sequence direction is caller to callee, then return where relevant. Label static trace vs observed runtime.

## Activity-style flowchart

```mermaid
flowchart TD
    S([Start]) --> I[Read input]
    I --> V{Valid?}
    V -->|Yes| P[Process]
    V -->|No| E[Show error]
    P --> X([End])
    E --> X
```

Model actual loop, exit and failure behavior; include a loop back only if observed. Quote labels when needed. Do not use an unsupported activityDiagram directive.

## Entity relationships

```mermaid
erDiagram
    CUSTOMER ||--o{ ORDER : places
    CUSTOMER {
        int customer_id PK
    }
    ORDER {
        int order_id PK
        int customer_id FK
    }
```

Example is synthetic. Verify entities, fields, keys and cardinality from actual schema/constraints. Distinguish logical in-memory associations from physical database foreign keys. When unknown, use a simpler labeled data model instead of speculative ER cardinality.

## QA

Check all nodes, labels and edge types against evidence; close blocks, use unique IDs, quote complex flow labels, and balance sequence alt/else/end. If a local Mermaid renderer is installed, validate in a temporary output folder without fetching packages. Do not claim render success unless performed. Retain a short legend for any non-obvious edges.
