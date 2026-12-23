# Lesson Style Guide

This guide defines the teaching standard for every new or substantially revised lesson.

## Teaching contract

A reader should finish with a stronger mental model and the ability to reason about the subject—not merely recognize its vocabulary. Write as a patient technical instructor: clear, precise, layered, and honest about uncertainty.

## Recommended structure

Adapt this outline to the topic; do not force irrelevant sections.

~~~markdown
# Lesson NNN — Clear, Specific Topic

**Path:** where this lesson belongs
**Prerequisites:** what the learner should understand first
**Level:** foundational / intermediate / advanced

## What you will learn
Observable learning outcomes.

## Why this matters
The real engineering problem and where it appears.

## 1. Build the mental model
Plain-language explanation and essential definitions.

## 2. Understand the mechanics
Step-by-step technical explanation.

## 3. Work through an example
State assumptions and reason through the example.

## 4. Visualize the subject
Mermaid diagram plus explanation of important paths.

## 5. Compare approaches
Trade-offs, constraints, and when each option is appropriate.

## 6. Failure modes and edge cases
What breaks, why, and how to reason about it.

## 7. Security and operations
Include when relevant to the subject.

## 8. Knowledge check
Questions, scenarios, or calculations.

## 9. Key takeaways
A short synthesis.

## Sources & Credits
Named authors/organizations and direct links.
~~~

## Explain in layers

1. Intuition: explain the problem without jargon.
2. Vocabulary: define the terms the learner needs.
3. Mechanics: show how the concept works.
4. Example: apply it to a concrete scenario.
5. Trade-offs: compare realistic alternatives.
6. Limits: show where the mental model breaks down.

Do not hide important complexity. Introduce it deliberately.

## Visuals

Choose a visual that matches the concept: flowchart for decisions, sequence diagram for interactions over time, state diagram for lifecycle, architecture diagram for responsibilities, table for structured comparisons, and timeline for ordering or evolution.

Every diagram must be readable, accurate, and discussed in prose. Avoid decoration and diagrams that merely restate a list.

## Worked examples

State whether examples are hypothetical or source-based. Define assumptions and units. Show intermediate reasoning and relevant boundary cases. Never present an illustrative architecture as a real company's internal design.

## Code

Code is optional and subordinate to the explanation. Use small snippets to illuminate a concept. State language/runtime assumptions and label pseudocode. Do not claim code is runnable or tested unless that is true. Full runnable projects, project scaffolding, and executable labs are outside the current scope.

## Tone and readability

- Prefer direct, active sentences.
- Explain acronyms on first use.
- Use descriptive headings and focused paragraphs.
- Use lists when they improve scanning, not as a substitute for explanation.
- Avoid hype, fake certainty, and filler.
- Explain why a recommendation follows from the constraints.

## Sources & Credits

List sources that materially informed the lesson. Name the author or organization, describe relevance briefly, and link directly. Credit creators when referring to their talks, playlists, articles, diagrams, repositories, or other work. Separate original explanation from adapted or source-derived material. Do not reproduce large copyrighted passages.

## Final quality checklist

- [ ] Prerequisites and outcomes are clear.
- [ ] The lesson explains why the topic matters.
- [ ] Terms are defined before use.
- [ ] The explanation progresses from simple to advanced.
- [ ] A worked example shows reasoning.
- [ ] Visuals clarify the subject and are explained.
- [ ] Alternatives and trade-offs are discussed.
- [ ] Important failures, edge cases, and security concerns are covered.
- [ ] Knowledge checks test understanding.
- [ ] Claims are supported by reliable sources.
- [ ] External creators and sources are credited.
- [ ] Assumptions and hypothetical values are labeled.
- [ ] No fabricated experience, benchmark, or test claim appears.
- [ ] Markdown and internal links are correct.
- [ ] The lesson fits the learning path and does not duplicate existing content.
