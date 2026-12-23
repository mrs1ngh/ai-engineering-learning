# From Software Engineer to AI Engineer

This path is for software engineers who want to build and operate applications whose behavior depends on foundation models. It focuses on AI application engineering, not the full discipline of training foundation models or conducting ML research.

The transition extends software engineering. APIs, databases, security, testing, distributed systems, and operations remain essential. The new responsibilities are managing probabilistic behavior, context, retrieval, model/tool interaction, evaluation, and model-specific cost and latency.

## 1. Audit the software foundation

Be comfortable with one production language and runtime; HTTP and API design; authentication and authorization; SQL, indexes, transactions and migrations; queues, retries and idempotency; Git, Linux, containers, CI/CD and cloud basics; testing; logging, metrics, tracing and debugging.

**Checkpoint:** build a small authenticated backend with persistence, a background worker, tests, structured logs, and a deployable container. Be able to diagnose a failed request and a duplicate job.

## 2. Learn the model interface

Study tokens and tokenization, context windows, message roles, generation behavior, structured outputs, tool calling, streaming, timeouts, rate limits, provider errors, model selection and version changes.

Build an API-backed feature that validates structured model output, handles failures, and records model/version, latency, token usage and outcome. Valid JSON is not necessarily a correct answer: schema validation checks shape; domain validation checks meaning and permissions.

## 3. Learn context engineering and retrieval

Study ingestion, parsing, provenance, chunking, metadata, embeddings, vector and lexical search, hybrid retrieval, filtering by tenant and permissions, reranking, context assembly, freshness, deletion and re-indexing.

Build a document assistant with a labeled dataset. Measure retrieval separately from answer quality. Include missing-answer, stale-document, adversarial and permission-boundary cases. A vector database is an implementation choice, not the definition of RAG.

## 4. Learn evaluation before agents

Build a fixed evaluation set containing representative success cases, ambiguous requests, unanswerable questions, conflicting sources, prompt injection, sensitive-data cases, tool failures and timeouts.

Evaluate routing, retrieval, schema validity, correctness, grounding, task completion, policy compliance, latency and cost. Prefer deterministic checks where possible. Calibrate model-based graders against human-reviewed examples and preserve regression cases across releases.

## 5. Build workflows before agents

Many tasks are better handled by deterministic workflows with model calls than by autonomous loops. Learn prompt chaining, routing, parallel steps, state machines, tool schemas, input validation, step/time/token budgets, stop conditions, recovery, idempotency and human approval.

A tool call is a request for an action, not authorization. The application—not the model—must enforce identity, permissions, scope, validation and audit logging.

## 6. Make it safe and operable

Address prompt injection from users, retrieved documents and tool output; cross-tenant leakage; secrets in prompts or traces; unsafe actions; provider outages; model changes; rate limits; runaway loops; PII retention; deletion; and audit requirements.

Trace retrieval, model calls, tools, validation and retries. Monitor quality, latency, cost and task outcomes together. A fast but incorrect answer is not a successful optimization.

## 7. Capstone: support-operations assistant

Build a fictional SaaS support assistant with:
- Authenticated, tenant-aware API and versioned documentation search.
- Answers with source references and an explicit “not found” path.
- A read-only ticket lookup tool.
- A draft-reply action that requires human approval before sending.
- Evaluation cases for normal, ambiguous, adversarial and permission-sensitive inputs.
- Traces, metrics, logs, cost tracking and a Dockerized deployment.
- Runbooks for provider outage, retrieval failure, bad release and data deletion.

Deliver architecture and data-flow diagrams, API/tool contracts, data and access-control models, evaluation reports, threat model, deployment instructions and decision records.

## 8. Study sequence

1. Backend engineering and distributed systems.
2. Model APIs, tokens, context and structured outputs.
3. Ingestion, embeddings, retrieval and RAG.
4. Evaluation and regression testing.
5. Workflow orchestration and tool calling.
6. Agent patterns, state, memory and human approval.
7. Security, observability, deployment and cost.
8. Multimodal applications or model serving when a project requires them.

You do not need to train a foundation model or learn every framework before building useful applications. You do need to understand the components you deploy.

## Sources & credits

- OpenAI, [Agents SDK](https://openai.github.io/openai-agents-python/) — agent, tool, session, guardrail and tracing primitives.
- OpenAI, [Evaluate agent workflows](https://developers.openai.com/api/docs/guides/agent-evals) — trace inspection and repeatable evaluation.
- Anthropic, [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) — workflow patterns and choosing simple designs before autonomous agents.
- Google, [Machine Learning Crash Course](https://developers.google.com/machine-learning/crash-course) — ML foundations for engineers.
- Google, [Site Reliability Engineering](https://sre.google/sre-book/table-of-contents/) — reliability practices for production systems.

Frameworks change. Check current official documentation and pin versions in runnable projects.
