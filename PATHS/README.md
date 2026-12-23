# Learning Paths

This repository is a guided study mine. Follow the paths to understand what to learn, in what order, why each subject matters, and how it contributes to a professional capability. Lessons prioritize explanation and reasoning over runnable projects.

## Start with the shared foundation

[Lesson 001 — Build a Reliable API, Not Just an Endpoint](./00-shared-foundations/001-build-a-reliable-api.md) introduces API contracts, persistence, authorization, idempotency, testing concepts, and operational reasoning.

## Path A — Software engineer to AI engineer

[Detailed transition guide](./software-engineer-to-ai-engineer.md)

Study in this order:
1. Software engineering foundations: programming, APIs, databases, networking, testing, security, and operations.
2. Model fundamentals: tokens, context windows, inference, model behavior, structured outputs, and limitations.
3. Context engineering: instructions, context selection, provenance, and untrusted input.
4. Retrieval and RAG: ingestion, chunking, embeddings, lexical/vector/hybrid search, reranking, and access control.
5. Evaluation: datasets, metrics, graders, human review, regression, and failure analysis.
6. Workflows and agents: orchestration, tool contracts, state, memory, budgets, and stop conditions.
7. Production AI engineering: privacy, safety, security, tracing, latency, cost, deployment, and operations.

First lesson: [Model APIs, Structured Outputs, and Trust Boundaries](../AI-and-Engineering/001-model-apis-and-structured-output/).

## Path B — Software engineer to forward deployed engineer

[Detailed transition guide](./forward-deployed-engineer.md)

Study in this order:
1. Software foundations and debugging unfamiliar systems.
2. Customer discovery, stakeholder interviews, and process observation.
3. Current-state workflow mapping, bottleneck analysis, and baseline measurement.
4. Requirements, acceptance criteria, and risk-based automation boundaries.
5. Enterprise integration: identity, APIs, webhooks, data pipelines, and permissions.
6. Evaluation, prototyping, shadow mode, pilot, rollout, rollback, and support.
7. Enablement, handover, communication, and measurable customer outcomes.

First lesson: [Discover, Map, and Qualify a Customer Workflow](./forward-deployed-engineer/001-discover-map-and-qualify-a-workflow.md).

## Path C — AI-native software engineering

[Detailed guide](./ai-native-software-engineering.md)

Study in this order:
1. Understand repositories, architecture, tests, and existing behavior.
2. Write clear specifications and bounded tasks for AI assistance.
3. Use AI to reason about code, tests, debugging, refactoring, and documentation.
4. Verify generated changes with source review and independent evidence.
5. Understand coding-agent permissions, isolation, secrets, and security.
6. Measure quality, rework, and review burden rather than assuming productivity gains.

First lesson: [Map a Repository Before Delegating Work](./ai-native-software-engineering/001-repository-mapping-and-bounded-delegation.md).

## System design throughout the paths

- **HLD** explains system responsibilities, boundaries, data flows, quality attributes, capacity, reliability, and operational properties.
- **LLD** explains domain models, contracts, state transitions, algorithms, concurrency, and component interactions.

The [Multi-Tenant Notification Platform](../Real-World-System-Design/001-notification-platform/) is a guided reference case study connecting both levels. It is a teaching example, not a runnable project.

## How to progress

For each topic, aim to:
- Explain the problem and key concepts without relying on memorized definitions.
- Reconstruct the diagrams and explain the relationships.
- Work through examples and calculations independently.
- Compare at least two plausible approaches and state when each is appropriate.
- Identify failure modes, security boundaries, and operational consequences.
- Answer the lesson's knowledge checks and explain where your understanding is uncertain.

## Reference resources

See [Reference Resources](./REFERENCE-RESOURCES.md) for credited playlists and primary documentation. External resources are starting points; lessons here provide independently written explanations and guided study.
