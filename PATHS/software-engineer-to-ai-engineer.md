# From Software Engineer to AI Engineer

This path is for software engineers who want to build and operate applications whose behavior depends on foundation models. It focuses on AI application engineering, not the full discipline of training foundation models or conducting ML research.

The transition extends software engineering. APIs, databases, security, testing, distributed systems, and operations remain essential. New responsibilities include managing probabilistic behavior, context, retrieval, model/tool interaction, evaluation, and model-specific cost and latency.

## 1. Audit the software foundation

Be comfortable with one production language and runtime; HTTP and API design; authentication and authorization; SQL, indexes, transactions and migrations; queues, retries and idempotency; Git, Linux, containers, CI/CD and cloud basics; testing; logging, metrics, tracing and debugging.

Start with the shared [Build a Reliable API lesson](./00-shared-foundations/001-build-a-reliable-api.md).

## 2. Learn the model interface

Study tokens and tokenization, context windows, message roles, generation behavior, structured outputs, tool calling, streaming, timeouts, rate limits, provider errors, model selection, and version changes.

Start with [Model APIs, Structured Outputs, and Trust Boundaries](../AI-and-Engineering/001-model-apis-and-structured-output/). Build an API-backed feature that validates structured output, handles failures, and records model/version, latency, token usage, and outcome. Valid JSON is not necessarily a correct answer.

## 3. Learn context engineering and retrieval

Study ingestion, parsing, provenance, chunking, metadata, embeddings, vector and lexical search, hybrid retrieval, filtering by tenant and permissions, reranking, context assembly, freshness, deletion, and re-indexing.

Build a document assistant with a labeled dataset. Measure retrieval separately from answer quality. Include missing-answer, stale-document, adversarial, and permission-boundary cases. A vector database is an implementation choice, not the definition of RAG.

## 4. Learn evaluation before agents

Build a fixed evaluation set containing representative success cases, ambiguous requests, unanswerable questions, conflicting sources, prompt injection, sensitive-data cases, tool failures, and timeouts.

Evaluate routing, retrieval, schema validity, correctness, grounding, task completion, policy compliance, latency, and cost. Prefer deterministic checks where possible. Calibrate model-based graders against human-reviewed examples and preserve regression cases.

## 5. Build workflows before agents

Many tasks are better handled by deterministic workflows with model calls than autonomous loops. Learn prompt chaining, routing, parallel steps, state machines, tool schemas, input validation, step/time/token budgets, stop conditions, recovery, idempotency, and human approval.

A tool call is a request for an action, not authorization. The application—not the model—must enforce identity, permissions, scope, validation, and audit logging.

## 6. Make it safe and operable

Address prompt injection from users, retrieved documents, and tool output; cross-tenant leakage; secrets in prompts or traces; unsafe actions; provider outages; model changes; rate limits; runaway loops; PII retention; deletion; and audit requirements.

Trace retrieval, model calls, tools, validation, and retries. Monitor quality, latency, cost, and task outcomes together.

## 7. Capstone: support-operations assistant

Build a fictional SaaS support assistant with authenticated tenant-aware APIs, versioned documentation search, source-referenced answers, explicit not-found behavior, read-only ticket lookup, draft replies requiring approval, adversarial and permission-sensitive evaluations, traces, metrics, cost tracking, and Docker deployment.

Deliver architecture/data-flow diagrams, API/tool contracts, access-control model, evaluation report, threat model, deployment instructions, and runbooks.

## Sources & credits

- OpenAI, [Agents SDK](https://openai.github.io/openai-agents-python/).
- OpenAI, [Evaluate agent workflows](https://developers.openai.com/api/docs/guides/agent-evals).
- Anthropic, [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents).
- Google, [Machine Learning Crash Course](https://developers.google.com/machine-learning/crash-course).
- Google, [Site Reliability Engineering](https://sre.google/sre-book/table-of-contents/).

Frameworks change. Check current official documentation and pin versions in runnable projects.
