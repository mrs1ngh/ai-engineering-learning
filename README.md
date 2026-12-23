# AI Engineering Learning

A practical engineering curriculum for building, shipping, and operating software in the AI era.

This repository is for engineers who want more than interview topics or framework tutorials. It is organized as a progression of capabilities: understand software deeply, design systems that survive real workloads, use AI tools effectively while preserving engineering judgment, build AI-powered products, and deliver those products in real customer environments.

You do not need to become a machine-learning researcher to become an AI engineer. You do need strong software fundamentals, an understanding of model behavior and limitations, and the ability to evaluate and operate the complete system.

## Start learning

If you are new to the material, begin with [Build a Reliable API, Not Just an Endpoint](./PATHS/00-shared-foundations/001-build-a-reliable-api.md). Then choose a specialization from the paths below. The [learning-path index](./PATHS/README.md) shows the sequence and first practical lessons.

## Choose a learning path

| Path | Intended outcome | Start here |
|---|---|---|
| Software engineer → AI engineer | Extend software skills into production AI application engineering | [Transition path](./PATHS/software-engineer-to-ai-engineer.md) |
| Software engineer → forward deployed engineer | Discover customer problems, integrate systems, deploy solutions, and own outcomes | [FDE path](./PATHS/forward-deployed-engineer.md) |
| AI-native software engineering | Use coding agents without surrendering correctness, security, or maintainability | [AI-native engineering](./PATHS/ai-native-software-engineering.md) |
| Systems and architecture | Reason from requirements through implementation, scale, reliability, and operations | [Curriculum map](./PATHS/README.md) |

These paths share a common foundation. They are not mutually exclusive job titles or promises of employment. Roles vary by organization; use the paths to build demonstrable capabilities.

## The curriculum is capability-first

1. **Build software well.** Programming, data structures, databases, APIs, testing, Git, Linux, networking, debugging, and maintainable code.
2. **Reason about systems.** Requirements, interfaces, data models, architecture, concurrency, distributed systems, security, reliability, observability, and cost.
3. **Work effectively with AI.** AI-assisted development, code review, test generation, repository understanding, context management, tool use, and verification.
4. **Build AI-powered applications.** Model APIs, structured outputs, retrieval, embeddings, RAG, workflows, agents, evaluation, safety, and human oversight.
5. **Ship and operate.** Cloud deployment, CI/CD, telemetry, incident response, performance, governance, customer integration, and measurable outcomes.
6. **Grow through projects.** Produce inspectable artifacts: code, tests, architecture decisions, evaluations, deployment instructions, runbooks, and written trade-offs.

## How to use the material

- Follow a path in order if you are learning the discipline for the first time.
- If you already know a topic, use its guide as a reference and complete the practical exercise.
- Build the projects; reading alone is not evidence of competence.
- Keep a decision log. Explain why a design was chosen and what would make you change it.
- Use AI tools as collaborators, not authorities. Verify code, tests, sources, security assumptions, and runtime behavior.
- Revisit lessons as tools and practices evolve. Separate stable engineering principles from version-specific implementation details.

## Repository map

| Directory | Purpose |
|---|---|
| [PATHS](./PATHS/) | Sequenced learning journeys and career transitions |
| [HLD](./HLD/) | System boundaries, architecture, quality attributes, scale, and reliability |
| [LLD](./LLD/) | Code-level modeling, interfaces, patterns, concurrency, and testing |
| [Real-World-System-Design](./Real-World-System-Design/) | End-to-end reference designs and project case studies |
| [AI-and-Engineering](./AI-and-Engineering/) | AI application engineering, model integration, evaluation, and operations |

HLD and LLD are lenses used throughout the paths—not isolated academic silos that must be completed before building anything.

## What a complete guide should deliver

A substantial guide should help a reader do something they could not do confidently before. Depending on the topic, it should include the problem, users, constraints, explicit assumptions, first-principles explanation, worked design or implementation, diagrams and code where useful, alternatives and failure modes, security implications, tests or evaluation criteria, operational signals, exercises, and direct source links.

## Editorial standards

Accuracy matters more than publishing frequency. We distinguish facts from assumptions, vendor claims from independently verified results, and educational reference designs from proprietary implementations. We do not invent personal experience, production deployments, benchmarks, or test results. Every material external source is credited.

See [CONTRIBUTING.md](./CONTRIBUTING.md) and [ROADMAP.md](./ROADMAP.md).

## Scope

This is an independent educational resource. It is not affiliated with or endorsed by the companies, projects, or creators whose public materials may be referenced. Job titles and role expectations differ across organizations; career guides describe capabilities to develop, not guaranteed hiring criteria.

**The goal:** help engineers take a problem from an unclear user need to a reliable, maintainable, measurable software or AI system.
