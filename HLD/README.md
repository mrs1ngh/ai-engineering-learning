# High-Level Design (HLD)

High-Level Design explains the shape of a system before implementation details take over. It connects requirements and constraints to system boundaries, major components, data stores, communication paths, and operational properties.

This track covers:

- Turning product requirements into functional and quality requirements.
- Defining scope, system boundaries, dependencies, and ownership.
- Choosing architectural styles and decomposing responsibilities.
- Modeling read/write paths, APIs, events, and data movement.
- Estimating traffic, storage, bandwidth, and growth.
- Reasoning about consistency, availability, latency, and durability.
- Designing for failure, security, observability, and recovery.
- Recording decisions and explaining alternatives.

## Lessons

1. [From Requirements to Architecture](./001-thinking-like-a-system-architect/) — a worked introduction using a URL-shortening service.\n2. [Turning Requirements into Measurable Quality Attributes](./002-requirements-and-quality-attributes/) — translating stakeholder expectations into scenarios, measurable objectives, workload assumptions, and architecture decisions.

## How to read this track

Start with the problem and constraints. Do not begin by selecting a database, queue, or cloud service. A useful HLD explains why each major component exists and what would change if an assumption changed.
