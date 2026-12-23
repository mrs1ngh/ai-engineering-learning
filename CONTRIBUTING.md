# Contributor Guide

Thank you for helping make this a clear, accurate, and useful engineering study resource. Careful corrections, clearer explanations, better diagrams, and well-sourced topic proposals are valuable.

**Current scope: teaching and explanation.** Runnable projects, complete applications, executable labs, and project scaffolding are deliberately out of scope for now. Short code examples may be included when they clarify a concept; do not promise that this repository contains a runnable project.

## First steps

1. Read the [README](./README.md) to understand the purpose and scope.
2. Browse [Learning Paths](./PATHS/README.md) and the relevant track README.
3. Read the [Lesson Style Guide](./STYLE_GUIDE.md).
4. Search the repository for the topic and related terms to avoid duplication.
5. Check the source material and confirm that it supports the claims.

You do not need a local development environment: lessons are Markdown documents. You may edit through GitHub's web interface or use the local workflow below.

## Good first contributions

- Correct a factual error and add an authoritative reference.
- Explain a difficult paragraph more clearly without losing precision.
- Improve a Mermaid diagram or add a missing conceptual diagram.
- Add a worked example, edge case, trade-off, or failure scenario.
- Add a missing prerequisite explanation or knowledge check.
- Propose a lesson that fills a clearly identified curriculum gap.
- Improve navigation, headings, terminology, or broken links.

Search for the concept, synonyms, and broader topic first. If an existing lesson is close, improve it rather than creating a near-duplicate.

## Where content belongs

- PATHS — guided learning sequences and career-transition explanations.
- HLD — architecture, system boundaries, requirements, capacity, and reliability.
- LLD — domain models, interfaces, state, patterns, concurrency, and implementation reasoning.
- AI-and-Engineering — model integration, context, retrieval, agents, evaluation, and AI operations.
- Real-World-System-Design — detailed illustrative system-design case studies.

Follow the existing naming and numbering conventions. Do not renumber existing lessons to make a new topic fit.

## How to write a lesson

Write for a learner, not a search engine. A strong lesson states prerequisites and outcomes, explains why the subject matters, defines terms, builds a mental model, walks through a concrete example, uses diagrams where useful, compares alternatives, covers failure modes and security, and ends with knowledge checks and direct source credits.

Avoid shallow glossary dumps, unexplained jargon, giant unbroken paragraphs, generic claims, and unsupported superlatives. See the [Lesson Style Guide](./STYLE_GUIDE.md) for the recommended structure.

## Sources, attribution, and copyright

Whenever you use, adapt, summarize, or refer to another person's work:
- Name and credit the author, creator, organization, or project.
- Link directly to the original article, paper, documentation page, repository, talk, or other source.
- Explain what the source contributed and distinguish it from your own explanation.
- Prefer original papers, standards, official documentation, and primary engineering write-ups.
- Do not copy substantial text, transcripts, diagrams, or code without permission or a compatible license and required notices.
- Follow the original license when reusing code or licensed material.

A link alone is not enough if the reader cannot tell what the source contributed. Never present another creator's idea as this repository's original work.

## Accuracy and integrity

- Never invent personal experience, customer outcomes, benchmark results, production deployments, or test results.
- Never claim code, tests, or commands were run unless they actually were.
- Label hypothetical systems, numbers, calculations, and scenarios as illustrative.
- State assumptions and show calculations when quantitative reasoning matters.
- Distinguish facts, estimates, opinions, and vendor claims.
- For fast-changing tools, identify versions or access dates where useful and link current official docs.
- If a point is uncertain or disputed, say so.

## Diagrams and examples

Use Mermaid for conceptual architecture, sequence, flow, state, and relationship diagrams. Keep diagrams focused and explain the important paths in prose. Code examples are optional and subordinate to the explanation. State language assumptions and label pseudocode. Do not turn a conceptual lesson into an unmaintained application.

## Submit a contribution

### GitHub web editor

1. Open the file you want to improve.
2. Use GitHub's edit control to propose a change.
3. GitHub will guide you through creating a fork or branch and a pull request if needed.
4. Explain the teaching problem your change solves and list sources.

### Local workflow

~~~bash
git clone https://github.com/<your-account>/ai-engineering-learning.git
cd ai-engineering-learning
git checkout -b docs/<short-topic>
# Edit Markdown files
git diff --check
git diff
git add <changed-files>
git commit -m "docs: clarify <topic>"
git push -u origin docs/<short-topic>
~~~

Open a pull request from your branch to the upstream main branch. Do not commit directly to upstream main.

### Pull request checklist

- [ ] The change fits the teaching-only scope.
- [ ] I searched for existing coverage and avoided duplication.
- [ ] The explanation is clear, accurate, and appropriately scoped.
- [ ] Assumptions and hypothetical examples are labeled.
- [ ] Sources and creator credits include direct links.
- [ ] I have not copied substantial copyrighted material.
- [ ] Markdown, Mermaid diagrams, and relative links render correctly.
- [ ] I have stated what I did and did not verify.

## Review process

Maintainers may request clarification, stronger sources, a smaller scope, or changes to lesson structure. Review is about teaching quality and technical correctness. Not every proposal will be accepted; a topic may be deferred if prerequisites are missing, it duplicates existing material, or its sources are insufficient.

Open a GitHub issue for a topic proposal, correction, or contribution question. Use the issue templates where available. Thank you for contributing to a resource that helps engineers understand—not just memorize—how modern systems work.
