# Case Study 001 — A Multi-Tenant Notification Platform

**Purpose:** connect product requirements, HLD, LLD, data design, reliability, security, and operations in one system. This is an original educational reference design, not a description of a real company's internals.

## 1. Problem and scope

Build a service that accepts notification requests from tenant applications and delivers through email, SMS, or push providers.

In scope: authenticated submission, preference and suppression checks, asynchronous delivery, retries, provider adapters, status query, tenant isolation, and operational visibility. Out of scope: campaign authoring, provider procurement, billing, and guaranteed delivery to a human. Provider acceptance is not the same as inbox or handset delivery.

## 2. Actors and requirements

Actors: tenant application, recipient, provider, support operator, platform operator.

Functional requirements:
- Accept request with tenant, recipient, channel, template/data, and idempotency key.
- Enforce tenant identity, channel consent, and suppression rules.
- Persist accepted work before acknowledging it.
- Deliver asynchronously and record attempts.
- Retry transient failures under a bounded policy.
- Expose status without leaking another tenant's data.

Quality scenarios must be agreed with the product owner. For this exercise only, use illustrative targets: API acceptance p99 below 300 ms at an agreed peak; acknowledged work is not lost; delivery delay and errors are measured separately by channel.

## 3. Architecture

```mermaid
flowchart LR
  T[Tenant Application] --> G[API Gateway]
  G --> A[Notification API]
  A --> I[Identity + Tenant Policy]
  A --> DB[(Notification DB)]
  A --> O[Outbox Table]
  O --> P[Outbox Publisher]
  P --> Q[(Message Broker)]
  Q --> W[Delivery Workers]
  W --> C[Consent + Suppression]
  W --> R[Provider Router]
  R --> E[Email Adapter]
  R --> S[SMS Adapter]
  R --> U[Push Adapter]
  E --> V[External Provider]
  S --> V
  U --> V
  V --> CB[Callback Handler]
  CB --> DB
  W --> M[Metrics / Traces / Logs]
```

The transactional outbox addresses a dual-write gap: storing a notification and publishing a broker message are separate operations. Store the notification and outbox event in one database transaction; a publisher later sends the event. Publication may happen more than once, so consumers must be idempotent.

## 4. Core data model

| Table | Important fields | Purpose |
|---|---|---|
| notifications | id, tenant_id, recipient_ref, channel, status, created_at | Logical request |
| delivery_attempts | id, notification_id, attempt_no, provider, outcome | Attempt history |
| idempotency_keys | tenant_id, key, request_hash, response_ref | Deduplicate submission |
| outbox_events | id, aggregate_id, event_type, payload, published_at | Reliable publication |
| tenant_preferences | tenant_id, recipient_ref, channel, consent_state | Eligibility |

Use tenant-scoped uniqueness for idempotency keys. Enforce tenant filters in every query and consider database row-level security as defense in depth where supported. Define retention and deletion policies for message content and recipient identifiers.

## 5. API contracts

- POST /v1/notifications — submit and return an acceptance identifier.
- GET /v1/notifications/{id} — retrieve status within the caller's tenant.
- POST /v1/provider-callbacks/{provider} — authenticated provider callback.

Successful submission means durable acceptance, not delivery. Document callback authentication, replay protection, event ordering, and response semantics.

## 6. Delivery state and LLD

```mermaid
stateDiagram-v2
  [*] --> Accepted
  Accepted --> Queued
  Queued --> Sending
  Sending --> Delivered
  Sending --> RetryScheduled
  RetryScheduled --> Queued
  Sending --> Failed
  Accepted --> Suppressed
  Queued --> Suppressed
  Delivered --> [*]
  Failed --> [*]
  Suppressed --> [*]
```

Keep the logical notification separate from attempts. A timeout may mean the provider accepted the message but the response was lost. Record uncertainty; do not blindly create a new logical notification. Pass a stable idempotency key if the provider supports it; otherwise define reconciliation and duplicate risk.

## 7. Reliability decisions

| Concern | Design response | Residual risk |
|---|---|---|
| API crashes after DB write | Transactional outbox | Duplicate publication |
| Worker crashes mid-send | Lease expiry and retry | Provider may have accepted |
| Provider throttles | Per-provider rate limit and backoff | Queue age grows |
| Poison message | Bounded attempts and dead-letter queue | Manual remediation |
| Broker unavailable | Persist outbox and alert on age | Delivery backlog |
| Duplicate callback | Event deduplication | Provider may lack event IDs |
| Hot tenant | Fair scheduling and quotas | Isolation costs capacity |

Use exponential backoff with jitter, maximum attempts, an overall deadline, and retry classification. Do not retry consent rejection or invalid destinations as transient errors.

## 8. Security and privacy

Authenticate tenant callers and derive tenant identity from verified credentials. Authorize every read and mutation. Validate callback signatures and prevent replay where supported. Encrypt data in transit and at rest. Avoid logging message bodies, credentials, or unnecessary recipient data. Enforce consent, suppression, retention, and deletion. Audit operator access and privileged replays.

## 9. Observability

Measure API acceptance rate/latency, oldest unpublished outbox age, queue depth and oldest message age, delivery outcomes by channel/provider, retry and dead-letter counts, acceptance-to-provider time, tenant quota rejections, and authorization failures.

Trace a notification across API, outbox, broker, worker, adapter, and callback. Do not put sensitive message content into trace attributes.

## 10. Capacity exercise

Assume, purely for calculation, 2 million requests/day:
- Average arrival: 2,000,000 / 86,400 ≈ 23.1 requests/second.
- If peak is assumed to be 8 times average: about 185 requests/second.
- If retained notification plus metadata averages 2 KB: raw growth is about 4 GB/day before indexes, replicas, attempts, outbox retention, and backups.

These are illustrative assumptions. Real sizing needs burst shape, fan-out, payload distribution, provider quotas, retention, and measured processing time. Queue capacity must account for recovery objectives, not only normal throughput.

## 11. Validation plan

Test tenant isolation; duplicate submission; crash after DB commit but before publish; duplicate broker delivery; worker crash after provider acceptance; out-of-order callbacks; provider throttling; consent withdrawal; and authorized, audited dead-letter replay.

## 12. Extension challenges

1. Add priority queues for password resets versus marketing.
2. Design fair scheduling across tenants.
3. Add regional routing and data residency constraints.
4. Add template versioning.
5. Add AI-generated draft text while keeping authorization and consent outside model control; evaluate harmful or misleading output.

## Sources & credits

This case study, workload, diagrams, and data model are original educational material.

- AWS, [Transactional outbox pattern](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html).
- Apache Kafka, [Design](https://kafka.apache.org/documentation/#design).
- PostgreSQL, [Explicit Locking](https://www.postgresql.org/docs/current/explicit-locking.html).
- OWASP, [Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html).
- Google, [Site Reliability Engineering](https://sre.google/sre-book/table-of-contents/).
- Shrayansh Jain / Concept && Coding, [LLD playlist](https://www.youtube.com/playlist?list=PL6W8uoQQ2c61X_9e6Net0WdYZidm7zooW) and [HLD playlist](https://www.youtube.com/playlist?list=PL6W8uoQQ2c63W58rpNFDwdrBnq5G3EfT7) — credited topic inspiration; no playlist transcript or diagrams are reproduced.

This is a reference design. It has not been load-tested or deployed; numerical examples are assumptions, not measurements.
