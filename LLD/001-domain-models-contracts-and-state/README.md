# LLD 001 — Domain Models, Contracts, and State

## Why this matters

A system may have sensible services and databases yet fail because a component has unclear responsibilities, mutable state becomes inconsistent, or callers interpret an interface differently. Low-Level Design makes implementation boundaries explicit.

## Outcomes

Distinguish entities from value objects, express invariants, model state transitions, define behavioral interfaces, and test illegal transitions.

## 1. Start with behavior

A notification request is accepted, scheduled, attempted, and eventually reaches a terminal or retryable outcome. Write the rules before drawing classes:

- A notification belongs to one tenant.
- A request has stable identity.
- A delivery attempt is distinct from the logical notification.
- A terminal notification cannot silently return to pending.
- A retry creates a new attempt, not a new logical notification.
- Provider responses are external observations, not unquestionable truth.

## 2. Separate entity, value, and service

| Concept | Meaning | Example |
|---|---|---|
| Entity | Has identity over time | Notification |
| Value object | Defined by values; preferably immutable | RecipientAddress, RetryPolicy |
| Domain service | Coordinates behavior not owned by one entity | DeliveryEligibilityPolicy |
| Repository | Abstracts persistence | NotificationRepository |
| Adapter | Implements an external boundary | EmailProviderAdapter |

Do not create a class for every noun. An abstraction should protect an invariant or clarify a boundary.

## 3. Model state explicitly

```mermaid
stateDiagram-v2
  [*] --> Accepted
  Accepted --> Queued
  Queued --> Sending
  Sending --> Delivered
  Sending --> RetryScheduled: transient failure
  RetryScheduled --> Queued: retry due
  Sending --> Failed: permanent / exhausted
  Accepted --> Cancelled
  Queued --> Cancelled
  Delivered --> [*]
  Failed --> [*]
  Cancelled --> [*]
```

Late or out-of-order provider callbacks require explicit reconciliation rules.

A transition function should reject illegal movement:

```python
ALLOWED = {
    "accepted": {"queued", "cancelled"},
    "queued": {"sending", "cancelled"},
    "sending": {"delivered", "retry_scheduled", "failed"},
    "retry_scheduled": {"queued"},
    "delivered": set(), "failed": set(), "cancelled": set(),
}

def transition(current: str, target: str) -> str:
    if target not in ALLOWED[current]:
        raise ValueError(f"illegal transition: {current} -> {target}")
    return target
```

This demonstrates the rule, not persistence. Concurrent transitions need a transaction, optimistic version check, or another concurrency-control mechanism.

## 4. Define boundary contracts

```python
from dataclasses import dataclass
from typing import Protocol

@dataclass(frozen=True)
class SendCommand:
    destination: str
    body: str
    idempotency_key: str

@dataclass(frozen=True)
class ProviderReceipt:
    provider_message_id: str
    accepted: bool

class MessageProvider(Protocol):
    def send(self, command: SendCommand) -> ProviderReceipt: ...
```

Document timeout, retryability, error taxonomy, idempotency guarantees, rate limits, and privacy behavior. A type signature alone is not a complete contract.

## 5. Separate policy from mechanism

The domain decides eligibility and retry policy. The adapter translates a command into a provider-specific request. The worker coordinates persistence and adapter calls.

```mermaid
flowchart LR
  W[Delivery Worker] --> D[Domain Policy]
  W --> R[Notification Repository]
  W --> P[MessageProvider interface]
  P --> E[Email Adapter]
  P --> S[SMS Adapter]
  E --> V[External Provider]
  S --> X[External Provider]
```

Provider substitution and testing become easier. This does not imply each adapter needs a microservice.

## 6. Concurrency and persistence

Two workers may read the same queued notification. Without coordination both may send it. Claim work atomically, for example with a conditional database update, and attach a lease or attempt ID.

Exactly-once delivery across your database and an external provider is not something to assume. Design for at-least-once execution and idempotent effects where supported; reconcile uncertain outcomes explicitly.

## 7. Tests that protect the model

- Every allowed transition succeeds; every forbidden transition fails.
- Delivered notifications cannot be re-queued.
- A retry increments attempt identity without changing notification identity.
- Two workers cannot claim the same attempt under the chosen locking or lease design.
- Provider timeout creates an explicit uncertain or retryable outcome.
- A late callback cannot overwrite a newer state without reconciliation.

Use table-driven tests for transition matrices and database integration tests for concurrent claims. Unit tests alone cannot prove transaction isolation.

## 8. Exercises

1. Add a suppressed state and define valid entry transitions.
2. Decide whether cancellation is possible after provider acceptance.
3. Add transient, permanent, throttled, and unknown provider errors.
4. Write a concurrency test for two workers claiming one notification.
5. Draw the sequence when a provider accepts but its response is lost.

**Deliverable:** domain model, transition table, provider contract, persistence strategy, tests, and an ADR describing concurrency.

## Sources & credits

Original example and diagrams. Sources informing the modeling concepts:

- Martin Fowler, [Domain-Driven Design](https://martinfowler.com/bliki/DomainDrivenDesign.html).
- Martin Fowler, [Patterns of Enterprise Application Architecture](https://martinfowler.com/eaaCatalog/).
- Microsoft, [Domain analysis for microservices](https://learn.microsoft.com/en-us/azure/architecture/microservices/model/domain-analysis).
- PostgreSQL, [Explicit Locking](https://www.postgresql.org/docs/current/explicit-locking.html).

This is a teaching model, not a complete production notification implementation.
