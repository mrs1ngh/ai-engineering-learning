# Lesson 001 — Build a Reliable API, Not Just an Endpoint

**Place in the journey:** shared foundation for every learner. Complete this before specializing if you have not built and operated a small backend service.

## Outcomes

You will turn a product requirement into an HTTP contract, persist data safely, validate input, distinguish authentication from authorization, test failure cases, and explain what happens when a request is retried.

## 1. Start with a user problem

Imagine a team needs a service to record work items. Users can create, retrieve, update, and list their own items.

First write down:
- Actors: authenticated users and service operators.
- Core behavior: create, read, update, list.
- Boundary: the API owns work-item records; identity comes from a trusted authentication layer.
- Security invariant: a user must never read or modify another user's item.
- Reliability invariant: a transient database or network failure must not be reported as success.
- Data invariant: each item has a valid owner, title, status, and creation time.

“Make it secure” is too broad. Make it testable: every read and write is scoped by the authenticated principal, and a client-supplied owner ID is never trusted as proof of identity.

## 2. Trace one request end to end

```mermaid
sequenceDiagram
  participant C as Client
  participant A as API
  participant I as Identity
  participant S as Service
  participant D as Database
  C->>A: POST /v1/items
  A->>I: Validate credential
  I-->>A: Verified principal
  A->>S: CreateItem(principal, input)
  S->>S: Validate business rules
  S->>D: Insert with principal.user_id
  D-->>S: Stored record
  S-->>A: Created item
  A-->>C: 201 Created
```

The API obtains the principal from verified identity context; it does not accept an arbitrary owner identifier from the request body.

## 3. Define the contract

Example request:

```http
POST /v1/items
Authorization: Bearer <credential>
Content-Type: application/json

{"title":"Prepare deployment plan"}
```

Document required fields, validation rules, status codes, pagination, error shape, and compatibility policy. Never return database internals or secrets by default.

| Condition | Expected behavior |
|---|---|
| Missing or invalid credential | 401 Unauthorized |
| Authenticated but not permitted | 403, or 404 where existence must be concealed |
| Invalid title | Consistent documented 400 or 422 |
| Item does not exist | 404 Not Found |
| Database unavailable | 5xx; never claim success |
| Duplicate submission | Explicit idempotency behavior |

## 4. Model data and enforce invariants

```sql
CREATE TABLE work_items (
  id UUID PRIMARY KEY,
  owner_id UUID NOT NULL,
  title TEXT NOT NULL CHECK (length(trim(title)) BETWEEN 1 AND 200),
  status TEXT NOT NULL CHECK (status IN ('open', 'in_progress', 'done')),
  created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  updated_at TIMESTAMPTZ NOT NULL DEFAULT now()
);
CREATE INDEX work_items_owner_created
  ON work_items (owner_id, created_at DESC);
```

The index supports listing one owner's items by creation time. Indexes have write and storage costs; justify them against access patterns.

Always scope reads by owner in the query itself:

```sql
SELECT id, title, status, created_at
FROM work_items
WHERE id = :item_id AND owner_id = :authenticated_user_id;
```

## 5. Understand retries and idempotency

Networks fail ambiguously. A client sends a request, the server commits the row, and the response is lost. The client cannot know whether the operation happened.

For operations where duplicate execution matters, define an idempotency contract. Store the key, principal, request fingerprint, and result atomically with the operation. Reuse with the same request returns the prior result; reuse with a different request is rejected.

```mermaid
flowchart TD
  A[Request + idempotency key] --> B{Key exists?}
  B -- No --> C[Begin transaction]
  C --> D[Perform operation]
  D --> E[Store key and result atomically]
  E --> F[Commit and respond]
  B -- Yes --> G{Same principal and request?}
  G -- Yes --> H[Return stored result]
  G -- No --> I[Reject key reuse]
```

An in-memory map is insufficient in a multi-instance service: instances do not share it, and restarts lose it.

## 6. Test behavior

- Valid user creates an item and receives the documented response.
- Empty, whitespace-only, and overlong titles are rejected.
- User A cannot retrieve, update, or delete User B's item.
- Missing and invalid credentials are rejected.
- Database failure does not produce a success response.
- Concurrent requests with the same idempotency key create one logical operation.
- Pagination remains stable as new records arrive.
- Database constraints reject invalid states even if application validation is bypassed.

Use unit tests for business rules, database integration tests for SQL and transaction behavior, and API tests for the external contract. A mocked database cannot prove that a real constraint works.

## 7. Operate and debug it

Record structured events with request ID, route, status, duration, and safe error category. Do not log bearer tokens, passwords, secrets, or unnecessary personal data.

Useful signals: request rate, error rate, latency percentiles, database pool saturation, slow queries, and authentication failures. Debug by correlating request IDs, identifying the failing dependency boundary, reproducing with a test, and verifying the fix.

## 8. Assignment

Build the service in a language and framework you want to use professionally. Include:
1. OpenAPI or equivalent contract.
2. Database migration and ownership-safe queries.
3. Authentication integration (a local development identity stub is acceptable if labeled).
4. Unit, integration, and API tests.
5. Docker-based local setup and CI test command.
6. Structured logging and troubleshooting runbook.
7. An ADR explaining database choice and idempotency behavior.

Stretch: add a background worker that sends a notification when an item is created. Make delivery retryable and idempotent.

## 9. Check your understanding

1. Why is a user ID in a JSON body not sufficient authorization?
2. What ambiguity occurs when a response is lost after commit?
3. Why must the idempotency record and business operation be committed atomically?
4. Which test proves the SQL ownership predicate is enforced?
5. What would you measure before adding another index?

You are ready when you can explain the request path, demonstrate the isolation test, and reproduce the retry scenario.

## Sources & credits

Original teaching example. No external lesson text or diagrams are reproduced.

- IETF, [RFC 9110 — HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110).
- IETF, [RFC 9457 — Problem Details for HTTP APIs](https://www.rfc-editor.org/rfc/rfc9457).
- OWASP, [Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html).
- PostgreSQL, [Constraints](https://www.postgresql.org/docs/current/ddl-constraints.html) and [Indexes](https://www.postgresql.org/docs/current/indexes.html).
- IETF, [RFC 9333 — Idempotency-Key HTTP Header Field](https://www.rfc-editor.org/rfc/rfc9333).

Check the versions of the database and framework you use. This lesson does not claim that a runnable implementation or tests have been executed.
