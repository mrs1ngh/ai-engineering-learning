# AI Engineering Learning

A guided, in-depth study resource for engineers learning to design, understand, and build software in the AI era.

The purpose of this repository is teaching. Lessons explain concepts from first principles, connect them to real engineering decisions, use diagrams and worked examples, compare alternatives, and show how to reason about failures and trade-offs. Readers are welcome to experiment independently, but runnable projects and implementation repositories are deliberately outside the current scope.

## Start learning

Begin with the [Learning Paths](./PATHS/README.md). They explain what to study, in which order, why it matters, and how each topic connects to a role or capability.

If you are new to backend engineering, start with [Build a Reliable API, Not Just an Endpoint](./PATHS/00-shared-foundations/001-build-a-reliable-api.md). If you already have experience, use the path guides to identify gaps and enter at the right level.

## Choose your journey

| Journey | What you will learn |
|---|---|
| [Software engineer → AI engineer](./PATHS/software-engineer-to-ai-engineer.md) | Extend software fundamentals into model APIs, context, retrieval, evaluation, workflows, agents, and production AI systems. |
| [Software engineer → Forward Deployed Engineer](./PATHS/forward-deployed-engineer.md) | Discover customer problems, map workflows, integrate enterprise systems, deliver safely, and measure outcomes. |
| [AI-native software engineering](./PATHS/ai-native-software-engineering.md) | Use coding assistants and agents effectively while retaining engineering judgment, security, and verification. |
| [Shared foundations and systems](./PATHS/README.md) | Build the software, architecture, implementation, reliability, and operational knowledge that supports every path. |

These are capability journeys, not promises of employment or universal definitions of job titles.

## How the curriculum teaches

Each substantial lesson aims to include, as appropriate:

1. **Orientation:** where the topic fits, prerequisites, learning outcomes, and why it matters.
2. **First principles:** definitions, mental models, and the problem being solved.
3. **Guided explanation:** a logical progression from simple concepts to advanced details.
4. **Visual reasoning:** architecture, sequence, state, flow, comparison, or decision diagrams.
5. **Worked examples:** step-by-step reasoning with assumptions made explicit.
6. **Design judgment:** alternatives, trade-offs, constraints, and when not to use an approach.
7. **Failure and safety:** edge cases, concurrency, security, privacy, reliability, and operational concerns.
8. **Knowledge checks:** questions, thought exercises, scenarios, and ways to assess understanding.
9. **References and credits:** direct links to original sources and clear attribution.

Not every topic needs code. When code clarifies an idea, examples may be included, but the repository does not currently promise runnable projects, complete applications, or executable labs. Any pseudocode is labeled as such.

## Curriculum map

| Directory | What it teaches |
|---|---|
| [PATHS](./PATHS/) | Sequenced study journeys and career transitions |
| [HLD](./HLD/) | Requirements, architecture, system boundaries, scale, and reliability |
| [LLD](./LLD/) | Domain models, contracts, interfaces, state, concurrency, and implementation reasoning |
| [Real-World-System-Design](./Real-World-System-Design/) | Deep, illustrative end-to-end system design case studies |
| [AI-and-Engineering](./AI-and-Engineering/) | Model integration, context, RAG, agents, evaluation, safety, and AI operations |

HLD and LLD are design lenses used throughout the learning paths, not disconnected academic silos.

## How to study

- Follow a path in sequence when the subject is new to you.
- Read prerequisites when a lesson assumes knowledge you do not yet have.
- Pause at diagrams and try to explain each component and interaction in your own words.
- Work through calculations yourself and vary the assumptions to see how conclusions change.
- Answer the knowledge checks without looking at the explanation.
- Keep personal notes of concepts, trade-offs, and questions.
- Try your own implementations separately if that helps you learn; they are optional and are not required to follow this curriculum.
- Revisit references and version-sensitive topics as tools and standards evolve.

## Accuracy and editorial principles

We prioritize depth and correctness over page count. We distinguish established facts from assumptions, illustrative examples, and opinions. We do not invent production experience, customer results, benchmarks, or test outcomes. Material from other creators is credited with direct links; lessons are independently written and do not reproduce substantial copyrighted text or diagrams.

## Contributing

New contributors are welcome. Start with the [Contributor Guide](./CONTRIBUTING.md), which explains how to choose a topic, write or improve a lesson, cite sources, check links, and submit a pull request. The [Lesson Style Guide](./STYLE_GUIDE.md) provides the teaching structure and quality checklist.

## Scope

This is an independent educational resource, not affiliated with or endorsed by the companies, projects, or creators whose public materials may be referenced. Role expectations vary by organization; career guides describe capabilities to develop, not guaranteed hiring criteria.

**The goal:** help an engineer understand a subject deeply enough to explain it, reason about it, evaluate alternatives, and make sound decisions in real systems.
