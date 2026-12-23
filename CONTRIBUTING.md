# Contributing

The goal of this repository is to make difficult engineering topics easier to reason about without flattening the technical detail.

## Before proposing a change

- Search the relevant track to avoid duplicating an existing lesson.
- Prefer a focused lesson or correction over a broad, loosely connected article.
- Check whether the claim is already covered by official documentation or a primary source.
- Be clear about what is measured, assumed, inferred, or illustrative.

## Writing a lesson

A useful lesson usually includes:

1. **Problem and scope** — what is being designed or explained, and what is out of scope.
2. **Prerequisites** — concepts a reader should already know.
3. **Core explanation** — define terms before relying on them.
4. **Worked example** — show the reasoning, not only the final answer.
5. **Design choices** — compare realistic alternatives and their costs.
6. **Failure and edge cases** — explain what happens outside the happy path.
7. **Validation** — tests, calculations, or questions that help readers check their understanding.
8. **References** — link to primary sources and credit material from other authors.

Use diagrams when they clarify relationships or flows. Every arrow and component should have a purpose. Code should be runnable where practical; otherwise label it as pseudocode.

## Sources and attribution

- Link the original paper, specification, official documentation, or author's work.
- Credit diagrams, code, examples, and ideas that are adapted from another source.
- Do not copy large sections of copyrighted material.
- Separate your own explanation from sourced claims.
- Include versions and access dates when a source changes frequently.

## Technical quality

- Do not invent benchmark results, production experience, tests, or deployment claims.
- Label assumptions and show calculations.
- State limitations and cases where a proposed design is not appropriate.
- Prefer precise language over marketing terms.
- Explain acronyms on first use unless they are universal in the immediate context.

## Pull requests

Keep a pull request focused. Include:
- The problem it addresses.
- The relevant track and lesson.
- Sources used.
- How examples or code were checked.
- Any known limitations.

Corrections are welcome, including disagreements with an existing design when the alternative is supported by clear reasoning.
