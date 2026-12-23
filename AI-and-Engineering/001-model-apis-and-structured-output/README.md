# AI 001 — Model APIs, Structured Outputs, and Trust Boundaries

## Where this sits

This is the first AI application engineering lesson after shared API, database, testing, and security foundations. The goal is to integrate a probabilistic component behind a reliable software contract.

## Outcomes

Explain the model request lifecycle, design a narrow task contract, validate structured output, handle provider failures, and identify what the model must never decide.

## 1. A model call is a dependency call

A model API has latency, timeouts, rate limits, transient errors, quotas, version changes, and data-handling constraints. A syntactically valid response may still be factually wrong.

```mermaid
sequenceDiagram
  participant U as User
  participant A as Application
  participant P as Policy
  participant M as Model API
  U->>A: Request
  A->>P: Authenticate and authorize
  P-->>A: Allowed task + bounded context
  A->>M: Instructions + input + schema
  M-->>A: Candidate response
  A->>P: Parse, schema-check, domain-check
  P-->>A: Validated result or rejection
  A-->>U: Safe response or fallback
  Note over A: Consequential actions require application-side authorization
```

The model proposes a result. The application validates it and decides what happens next.

## 2. Define the task before the prompt

Weak task: “Read this message and do the right thing.”

Better task: “Classify the support message into one of four documented categories, extract a product identifier only if explicitly present, and request human review when ambiguous.”

Specify category definitions, required fields, missing-evidence behavior, untrusted input boundaries, maximum input size, response-time expectations, and invalid-output behavior.

## 3. Use a schema, then validate meaning

Illustrative JSON Schema:

```json
{
  "type": "object",
  "additionalProperties": false,
  "required": ["category", "product_id", "needs_human_review"],
  "properties": {
    "category": {"type": "string", "enum": ["billing", "technical", "account", "other"]},
    "product_id": {"type": ["string", "null"]},
    "needs_human_review": {"type": "boolean"}
  }
}
```

Three separate checks:
1. Parsing: is it valid JSON?
2. Schema validation: does it have the required shape?
3. Domain validation: is the product ID real, is the category supported by evidence, and may this caller access the record?

Structured output reduces formatting errors. It does not prove truth, completeness, or authorization.

## 4. Handle uncertainty and failure

| Failure | Application behavior |
|---|---|
| Timeout | Bounded retry only if safe; otherwise return retryable error |
| Rate limit | Respect provider guidance; queue or shed load |
| Invalid structure | Reject and record safe diagnostics |
| Unsupported claim | Ask for clarification or return unknown |
| Provider unavailable | Use documented fallback or fail clearly |
| Sensitive input | Apply data minimization and retention policy |

Do not retry every error. Retrying a permanent validation error wastes capacity; retrying a non-idempotent tool action may duplicate a side effect.

## 5. Context is a trust boundary

Treat user text, retrieved documents, tool results, and external content as data—not trusted instructions. Keep application policy separate from untrusted content. Minimize context sent to a provider. Never include secrets merely because the model might find them useful.

For retrieval applications, preserve document provenance and enforce tenant and document permissions before content enters model context.

## 6. Evaluate from the beginning

Create a fixed labeled dataset containing clear examples, ambiguous and incomplete messages, missing identifiers, contradictory evidence, prompt-injection attempts in quoted content, out-of-scope requests, sensitive requests, timeouts, and malformed outputs.

Measure precision/recall, schema-valid rate, abstention behavior, human-review rate, latency, and cost. Inspect failures individually; aggregate scores can hide rare high-impact failures.

## 7. Practical lab

Build a message-classification endpoint with:
1. Versioned request/response schema.
2. Authentication and rate limits.
3. Provider adapter isolating model-specific code.
4. Structured-output parsing and domain validation.
5. Timeout, retry, and fallback behavior.
6. Fixed evaluation dataset and regression command.
7. Safe logs for model/version, latency, token usage where available, outcome, and error category.

Do not log raw customer content by default. Decide what may be retained, for how long, and who can access it.

## 8. Questions

1. Why does valid JSON not imply a correct answer?
2. Which checks belong in application code?
3. What if the model returns a valid but unsupported category?
4. Why can retrying a tool action be unsafe?
5. Which evaluation case reveals a permission-boundary failure?

## Sources & credits

Original integration guide; no provider-specific documentation is reproduced.

- OpenAI, [API documentation](https://developers.openai.com/api/docs/).
- OpenAI, [Structured Outputs guide](https://developers.openai.com/api/docs/guides/structured-outputs).
- Anthropic, [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents).
- OWASP, [Top 10 for Large Language Model Applications](https://owasp.org/www-project-top-10-for-large-language-model-applications/).
- NIST, [AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework).

Check current provider model, schema, retention, and rate-limit documentation before implementation.
