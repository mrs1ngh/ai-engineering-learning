# AI Engineering Learning

A technical reading library for software engineers and AI engineers.

This repository is organized around the work engineers actually do: understand a problem, define constraints, design a system, reason about its components, implement it, and operate it reliably. It covers classical software and distributed systems alongside modern AI engineering.

The material is written as standalone lessons. You can read in sequence or use the repository as a reference when working through a specific design problem.

## Learning paths

| Track | What it covers |
|---|---|
| [High-Level Design (HLD)](./HLD/) | Requirements, boundaries, architecture, data flow, capacity, reliability, security, and system-level trade-offs. |
| [Low-Level Design (LLD)](./LLD/) | Interfaces, object and data models, component responsibilities, algorithms, concurrency, error handling, and tests. |
| [Real-World System Design](./Real-World-System-Design/) | End-to-end design exercises for systems such as ride-hailing, messaging, video, commerce, and payments. |
| [AI and Engineering](./AI-and-Engineering/) | Model behavior, inference, retrieval, evaluation, agents, orchestration, deployment, and production operations. |

## Where to start

- New to architecture? Start with [HLD: From Requirements to Architecture](./HLD/001-thinking-like-a-system-architect/).
- Want to move from architecture to implementation? Read the HLD and LLD tracks together.
- Prefer learning through a complete product problem? Browse [Real-World System Design](./Real-World-System-Design/).
- Working on AI-powered applications? Start in [AI and Engineering](./AI-and-Engineering/).

## What a lesson should contain

A lesson should teach a coherent subject, not just list terminology. Depending on the topic, expect:

- A clear problem statement, scope, and prerequisites.
- Concepts explained from first principles, with precise terminology.
- Diagrams that clarify boundaries, interactions, and data flow.
- Worked examples, calculations, and implementation sketches.
- Alternatives, trade-offs, failure modes, and operational considerations.
- Exercises or review questions that help test understanding.
- References to original documentation, research, and other source material.

Not every topic needs every artifact. Code, diagrams, PDFs, and exercises are included when they add real value rather than as decoration.

## Editorial and technical standards

- **Accuracy over novelty.** Claims should be supported by primary documentation or credible technical references.
- **Explicit assumptions.** Illustrative workloads, estimates, and architectures are labeled as examples, not presented as facts about a real company.
- **Clear attribution.** Research, articles, repositories, diagrams, and ideas from other authors are credited with direct links.
- **Useful depth.** Explain why a design works, where it breaks, and what alternatives cost.
- **No invented experience.** Examples are educational unless a source explicitly establishes otherwise; the repository does not claim personal deployments, experiments, or benchmarks that were not performed.
- **Readable engineering prose.** Avoid hype, filler, unexplained acronym lists, and diagrams that do not support the explanation.

## Repository structure

```text
HLD/                         System-level architecture
LLD/                         Component- and code-level design
Real-World-System-Design/    Complete design exercises
AI-and-Engineering/          Applied AI systems and operations
```

Each track has its own index. Individual lessons live in numbered directories so that references remain stable as the library grows.

## Contributing and corrections

Technical corrections, better references, and well-reasoned alternative designs are welcome. See [CONTRIBUTING.md](./CONTRIBUTING.md) before opening an issue or pull request.

## Scope

This is an independent educational resource. It is not affiliated with, endorsed by, or a source of inside information about any company whose products are used as examples. A system design exercise is a reasoned reference design, not a claim about a company's proprietary architecture.

---

Start with the [HLD index](./HLD/) or choose the track most relevant to the problem you are solving.
