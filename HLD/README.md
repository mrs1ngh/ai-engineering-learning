# System Design: Architecture and Operations

This material develops the ability to reason about a system before and after implementation. “HLD” is one useful label for system-level decisions, but the work is not limited to drawing architecture diagrams.

Learn to move from an unclear problem to explicit requirements, boundaries, contracts, data flows, capacity assumptions, failure behavior, security controls and operational objectives. Then revisit those decisions as the system is implemented and operated.

## Core capabilities

- Discover requirements, constraints, users and system boundaries.
- Express quality attributes as measurable scenarios and objectives.
- Choose domain boundaries and architecture styles without premature service splitting.
- Design APIs, events, storage, data ownership and lifecycle.
- Estimate traffic, storage, throughput, latency and recovery capacity.
- Reason about consistency, distributed transactions, queues and concurrency.
- Design caching, partitioning, replication, CDN and search.
- Plan reliability, security, observability, incident response and recovery.
- Record decisions, alternatives, risks and triggers for revisiting them.

## Lessons currently available

1. [From Requirements to Architecture](./001-thinking-like-a-system-architect/) — first-pass reasoning using an illustrative URL-shortening system.
2. [Turning Requirements into Measurable Quality Attributes](./002-requirements-and-quality-attributes/) — scenario-based requirements, objectives, workload assumptions and architecture consequences.

## How this connects to the rest of the curriculum

Use these guides alongside [learning paths](../PATHS/README.md), [LLD](../LLD/), and [end-to-end system case studies](../Real-World-System-Design/). Every substantial project should connect product requirements to component contracts and operational behavior.

The next lessons should deepen architecture styles, data and messaging, distributed transactions, caching, storage, scaling, reliability and security through worked systems—not isolated glossary pages.
