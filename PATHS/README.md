# Learning Paths

The curriculum is organized around engineering outcomes rather than traditional subject silos. Learners move from building software, to designing systems, to delivering complete products, then specialize in AI engineering or forward-deployed work.

## Reference resources

See [Reference Resources](./REFERENCE-RESOURCES.md) for credited playlists and primary documentation used to shape the curriculum. These resources are starting points; lessons in this repository are independently written and expanded with practical engineering work.

## Shared foundation

Every path builds on programming fluency; data structures and algorithms; runtime, memory, processes and concurrency; Git and Linux; HTTP and networking; APIs and authentication; SQL, transactions and caching; queues and background work; testing; security; CI/CD; deployment; observability; and technical communication.

Learn a concept, apply it, and deepen it when a project exposes the need. Do not wait to master every tool before building.

## Path A — Software engineer to AI engineer

[Detailed guide](./software-engineer-to-ai-engineer.md)

1. Audit backend and software-engineering foundations.
2. Learn model APIs, tokens, context windows, structured outputs, streaming, and model limitations.
3. Build ingestion, embeddings, retrieval, and RAG with measurable retrieval quality.
4. Learn evaluation and regression testing before adding complex agent behavior.
5. Build bounded workflows, tool calling, state, and agents where justified.
6. Add permissions, safety controls, human approval, tracing, and cost/latency budgets.
7. Deploy and operate a complete AI application.

## Path B — Software engineer to forward deployed engineer

[Detailed guide](./forward-deployed-engineer.md)

1. Become effective at debugging unfamiliar systems and integrating APIs.
2. Learn customer discovery and current-state process mapping.
3. Translate ambiguous workflows into measurable acceptance criteria.
4. Build secure integrations with identity, data, and business systems.
5. Prototype, evaluate, shadow, pilot, deploy, and support solutions.
6. Train users, document operations, and transfer ownership.
7. Turn repeated customer-specific work into reusable product capabilities.

## Path C — AI-native software engineering

[Detailed guide](./ai-native-software-engineering.md)

1. Use AI to understand unfamiliar repositories and existing behavior.
2. Delegate bounded changes with context, constraints, and acceptance criteria.
3. Use AI for tests, refactors, debugging, and documentation while verifying results.
4. Apply threat modeling, dependency review, secret handling, and data boundaries.
5. Give coding agents scoped permissions, budgets, logs, and approval gates.
6. Measure quality and cycle time rather than assuming AI improves them.

## System design runs through every path

HLD asks which responsibilities, boundaries, data flows, and operational properties the system needs. LLD asks which contracts, types, state transitions, algorithms, and interactions implement those responsibilities.

A notification system, for example, needs queue architecture and capacity planning, but also message state models, idempotency, provider interfaces, concurrency control, and tests. An AI feature adds evaluation datasets, context and prompt versioning, tool permissions, and cost/latency budgets.

## Project ladder

| Stage | Project | Evidence |
|---|---|---|
| Software foundations | Authenticated CRUD API | Contract, schema, migrations, tests, logs |
| Reliability | Background job processor | Retry policy, idempotency, dead-letter handling, metrics |
| System design | Notification or booking service | Architecture, capacity model, failure analysis, ADRs |
| AI application | Grounded knowledge assistant | Ingestion, retrieval and answer evaluations, traces |
| Agentic workflow | Human-approved operations assistant | Tool schemas, permissions, budgets, trajectory tests |
| FDE capstone | Customer workflow integration | Discovery brief, integration, acceptance report, runbook, training |

A project is not complete because a demo worked once. Another engineer should be able to run it, understand its boundaries, verify behavior, and operate it safely.

## Progress checks

For each stage, can you explain the problem and constraints, implement the smallest correct version, test failures, reason about load and abuse, debug it with evidence, and describe how you verified AI-generated contributions?

Skip material you can demonstrate—not the practical evidence.
