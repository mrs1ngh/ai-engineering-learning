# Component Design, Implementation and Verification

This track teaches how to turn system responsibilities into code that can be understood, tested, changed, and operated. LLD is not a catalog of design patterns. It is the practice of defining contracts, modeling state, choosing abstractions, handling concurrency, and proving behavior.

## Start here

1. [Domain Models, Contracts, and State](./001-domain-models-contracts-and-state/) — entities, value objects, invariants, state machines, provider contracts, concurrency, and tests.

## Core capabilities

- Model domains with entities, value objects, invariants, and explicit state transitions.
- Define interfaces, module boundaries, and dependency direction.
- Use composition and design patterns when they reduce coupling—not as ceremony.
- Design APIs and provider abstractions with clear contracts and error semantics.
- Handle transactions, concurrency, locking, idempotency, and resource lifecycle.
- Choose data structures and algorithms based on constraints and complexity.
- Validate input, handle failures, retry safely, and expose useful diagnostics.
- Test behavior with unit, integration, contract, and property-based techniques.
- Refactor safely and make code easier for humans and AI coding tools to navigate.

## AI-era implementation practice

AI assistants can help explore code, draft interfaces, generate tests, and propose refactors. They can also produce plausible code with incorrect assumptions. Each guide should show where AI assistance is useful, what context and constraints to provide, how to review the diff, and which tests or runtime evidence establish correctness. Tool-using coding agents require explicit permissions and human approval for risky actions.

A complete design exercise states requirements, models responsibilities and state, shows interactions, includes implementation examples, covers failure and concurrency, and explains alternatives. A pattern name alone is not a lesson.
