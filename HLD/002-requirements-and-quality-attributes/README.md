# HLD: Turning Requirements into Measurable Quality Attributes

A system can satisfy every visible feature and still fail its users. A notification service may successfully accept a request, store it, and hand it to a worker—but deliver the message too late to be useful. A file service may return the correct object while exposing it to the wrong tenant. A search API may work at low traffic and become unusable during a campaign.

High-Level Design (HLD) must make these expectations explicit before they become architecture decisions. This lesson shows how to move from stakeholder language to testable requirements, then use those requirements to compare designs.

The running example is an illustrative notification service. It is an educational reference design, not a description of any company's internal system.

## 1. Separate behavior from quality

A functional requirement describes a capability or observable behavior:

- An application can submit a notification request.
- A recipient can have channel preferences.
- The service can send through email, SMS, or push providers.
- A caller can query the state of a request.
- An operator can suppress delivery to an invalid or opted-out destination.

A quality attribute describes a property of that behavior or of the system:

- How quickly is a request accepted?
- How long may delivery take?
- What happens when a provider is unavailable?
- Can one tenant consume another tenant's capacity?
- How much delivery state must survive a regional outage?
- How can an operator determine why a notification was delayed?

These categories interact. “Send a password-reset email” is functional. “95% of accepted password-reset requests reach a provider within 30 seconds” is a measurable delivery objective. The latter influences queue design, prioritization, provider selection, retry policy, and monitoring.

Do not turn every quality attribute into a universal target. The right target depends on the user journey, business impact, legal obligations, and cost.

## 2. Elicit requirements from scenarios

Stakeholders often describe desired outcomes in broad terms:

| Stakeholder statement | What is missing |
|---|---|
| “It must be fast.” | Which operation, under what load, measured at which boundary, and at what percentile? |
| “It must never lose a notification.” | Does this mean accepted requests, provider submissions, or confirmed delivery? What is the recovery point? |
| “It should scale.” | Which workload grows: tenants, requests, recipients, payload size, or provider callbacks? |
| “It must be secure.” | Which actors, assets, threats, permissions, and audit obligations matter? |
| “It should be highly available.” | Which user-visible operation, over what time window, and during which failures? |

A useful elicitation sequence is:

1. Identify the actor and goal.
2. Describe the trigger and expected result.
3. Define the system boundary and external dependencies.
4. State the operating conditions and workload.
5. Identify what failure would mean to the actor.
6. Choose a measurable indicator and an acceptance threshold.
7. Identify who owns the requirement and how it will be verified.

For example:

> When an authenticated application submits a valid password-reset notification, the API should acknowledge durable acceptance within 300 ms at the 99th percentile under the agreed peak workload. Delivery is a separate asynchronous objective.

This sentence makes an important distinction: API acceptance is not the same as delivery. A service that returns HTTP 202 before it has durably recorded the request has not necessarily met the stated contract.

## 3. Write quality-attribute scenarios

A quality attribute becomes useful to architects when it is expressed as a scenario rather than a label.

A practical scenario has six parts:

- **Source:** who or what initiates the event?
- **Stimulus:** what happens?
- **Environment:** under what operating conditions?
- **Artifact:** which part of the system is affected?
- **Response:** what should the system do?
- **Response measure:** how will success be judged?

Example:

| Element | Notification-service scenario |
|---|---|
| Source | A tenant application |
| Stimulus | Submits a valid password-reset request |
| Environment | Peak load, with one email provider degraded |
| Artifact | Acceptance API and delivery pipeline |
| Response | Persist the request, return an acceptance ID, route delivery through a healthy provider if policy allows |
| Measure | API p99 under 300 ms; eligible requests reach a provider within 30 seconds at the 95th percentile |

The numbers above are illustrative targets for the exercise. They are not universal recommendations. They must be validated against user expectations, provider behavior, and the economics of the service.

Scenarios expose missing decisions. “Use a backup provider” is incomplete until the design specifies whether providers are interchangeable, whether consent and regional rules permit failover, how duplicate sends are prevented, and what happens if the first provider accepted the message but its response was lost.

## 4. Turn vague qualities into indicators

A metric is not automatically a service objective. Define its numerator, denominator, measurement boundary, aggregation window, and exclusions.

| Quality concern | Possible indicator | Design questions |
|---|---|---|
| Latency | p50, p95, p99 request or delivery time | Which start and end events are measured? |
| Availability | Successful eligible operations / total eligible operations | Which errors count? Is a degraded response successful? |
| Durability | Accepted requests recoverable after a defined failure | At what point is acceptance acknowledged? |
| Throughput | Sustained and peak operations per second | What payload size and operation mix? |
| Scalability | Quality under a changing workload | Which resource or partition becomes the bottleneck? |
| Security | Unauthorized access and policy violations | Which trust boundaries and threat scenarios? |
| Operability | Time to detect, diagnose, and mitigate | Which telemetry and runbooks are required? |
| Maintainability | Change lead time, defect rate, testability | Can components evolve without coordinated releases? |
| Cost efficiency | Cost per accepted request or successful delivery | Which costs are included, and at what quality level? |

ISO/IEC 25010:2023 provides a product-quality model with nine characteristics, including functional suitability, performance efficiency, compatibility, interaction capability, reliability, security, maintainability, flexibility, and safety. It is a useful vocabulary for checking whether important dimensions have been missed; it does not prescribe the service-level targets for a particular product.

Cloud architecture frameworks provide another useful review lens. The AWS Well-Architected Framework groups guidance into operational excellence, security, reliability, performance efficiency, cost optimization, and sustainability. These are review perspectives, not a substitute for eliciting the actual requirements of the system being designed.

## 5. Define SLIs, SLOs, and the contract boundary

A **service-level indicator (SLI)** is a measurement of a service property. A **service-level objective (SLO)** is a target for an SLI over a stated window. A service-level agreement (SLA), where one exists, is a formal commitment with defined terms and consequences.

For the example service:

- Acceptance SLI: percentage of valid requests durably accepted.
- Acceptance SLO: 99.9% of eligible requests accepted successfully over a rolling 30-day window.
- Acceptance latency SLI: API response latency from request receipt to response.
- Delivery SLI: percentage of eligible messages submitted to a provider within the delivery objective.
- Delivery objective: 95% within 30 seconds for the password-reset class, measured from durable acceptance to provider acceptance.

These are example definitions, not claims that a provider's “accepted” status means the recipient saw the message. Email and SMS providers may expose submission, acceptance, delivery, bounce, or failure events with different semantics. Name the event being measured.

A useful SLO definition must answer:

1. What is the eligible event population?
2. What event starts the clock?
3. What event ends the clock?
4. What is the measurement window?
5. How are retries, cancellations, invalid destinations, and provider callbacks treated?
6. Which team owns the indicator and responds when it degrades?

Avoid an SLO such as “99.9% uptime” without defining what a user can successfully do. A health endpoint returning 200 while all notification requests are stuck in a queue is not meaningful availability from the customer's perspective.

For reliability budgeting, a 99.9% success objective permits 0.1% of eligible operations to fail during the defined window. The practical count depends on the denominator. If there are 10 million eligible operations in a month, 0.1% corresponds to 10,000 operations. This is why the measurement population must be explicit.

## 6. Connect requirements to architecture

Requirements should constrain architecture choices. They should not be copied into a document after the architecture has already been selected.

Consider three delivery objectives:

- Password-reset messages: low latency and high priority.
- Marketing messages: large bursts, lower urgency, strict opt-out enforcement.
- Security alerts: strong auditability and clear delivery status.

A single undifferentiated queue creates head-of-line blocking: a large marketing backlog can delay urgent messages. Separate logical queues or priority classes may help, but they introduce fairness, capacity reservation, and starvation questions.

A possible high-level flow is:

```mermaid
flowchart LR
  T[Tenant application] --> API[Acceptance API]
  API --> V[Validation and policy]
  V --> DB[(Durable request store)]
  DB --> O[Outbox / dispatch]
  O --> Q1[Urgent queue]
  O --> Q2[Bulk queue]
  Q1 --> W[Delivery workers]
  Q2 --> W
  W --> P[Provider adapter]
  P --> EXT[Email / SMS / push provider]
  EXT --> CB[Provider callbacks]
  CB --> S[Delivery state]
  S --> OBS[Metrics, traces, audit]
```

This diagram is intentionally logical. It does not imply that every box must be a separately deployed service.

Requirements create concrete design implications:

| Requirement | Possible design consequence | New risk introduced |
|---|---|---|
| Durable acceptance | Commit request before acknowledging; transactional outbox for dispatch | Write latency and outbox backlog |
| Priority delivery | Separate queues or weighted scheduling | Starvation and capacity fragmentation |
| Provider resilience | Provider adapters, health-aware routing, bounded retries | Duplicate delivery and inconsistent provider semantics |
| Tenant isolation | Per-tenant quotas and fair scheduling | Noisy-neighbor controls become operationally complex |
| Auditability | Append-only state transitions or immutable audit events | Storage growth and privacy/retention obligations |
| Delivery status | Correlation IDs and callback processing | Late, duplicate, or out-of-order callbacks |

Notice the pattern: each requirement shapes the design, and each design choice creates a new failure mode that must be addressed.

## 7. Model workload before sizing components

A workload model should describe more than average requests per second.

For the illustrative service, suppose:
- 2 million requests per day.
- 70% email, 20% push, 10% SMS.
- Peak-to-average request ratio of 8.
- Average payload metadata of 2 KB, excluding provider-side storage.
- 30 days of searchable request history.

Average request rate:

`2,000,000 / 86,400 ≈ 23.1 requests/second`

Illustrative peak rate:

`23.1 × 8 ≈ 185 requests/second`

Raw metadata volume per day:

`2,000,000 × 2 KB ≈ 4 GB/day`

Thirty days of raw request metadata:

`4 GB × 30 ≈ 120 GB`

These are rough decimal-unit estimates. Actual storage depends on indexes, replication, event history, retention, compression, and the definition of “2 KB.” The queue workload is also different from the API workload: retries, provider rate limits, callback volume, and backlog recovery can dominate worker capacity.

For a backlog of 500,000 messages and a sustainable drain rate of 250 messages/second, the idealized drain time is:

`500,000 / 250 = 2,000 seconds ≈ 33.3 minutes`

That estimate assumes no new arrivals, no retry amplification, no provider throttling, and no worker failures. A real recovery plan must account for ongoing traffic and provider quotas.

## 8. Prioritize conflicting qualities

Quality attributes compete. There is rarely a design that maximizes every property simultaneously.

Examples:

- Strong synchronous durability can increase acceptance latency.
- Aggressive retries can improve eventual delivery but overload an already unhealthy provider.
- Multi-region active-active operation can improve regional resilience while complicating ordering and duplicate prevention.
- Long retention improves investigation and reporting but increases storage cost, privacy exposure, and deletion complexity.
- Strict tenant isolation protects fairness but may leave capacity idle when one tenant is quiet.

Make the priority explicit. For password-reset delivery, latency and abuse resistance may dominate. For bulk marketing, throughput and cost may matter more, while the system still must enforce consent and opt-out requirements. A single global priority policy is unlikely to serve both well.

A lightweight decision record should capture:
- Context and requirement.
- Decision and alternatives considered.
- Expected benefit.
- Costs and risks accepted.
- Signals that would cause the decision to be revisited.

## 9. Define failure behavior as a requirement

For every important dependency, ask what the user experiences when it fails.

| Failure | Required behavior to decide |
|---|---|
| Database unavailable | Reject without falsely acknowledging durable acceptance, or use a separately justified durable buffer |
| Queue backlog grows | Alert on age as well as depth; protect urgent classes |
| Provider throttles requests | Respect provider limits, use bounded retries and jitter, avoid retry storms |
| Provider response times out after accepting | Treat outcome as ambiguous; use provider idempotency support where available and reconcile status |
| Callback is duplicated or delayed | Process idempotently and tolerate out-of-order state events |
| One tenant floods the API | Apply quotas and fair scheduling without starving other tenants |
| Region becomes unavailable | Define recovery point, recovery time, routing behavior, and data reconciliation |

“Retry on failure” is not a complete policy. Specify retryable errors, maximum attempts, backoff, jitter, total retry window, dead-letter handling, and who or what can replay messages. A timeout does not prove the remote operation failed; the remote side may have completed the work while the response was lost.

## 10. A practical requirements worksheet

Use this before drawing the architecture:

| Field | Example |
|---|---|
| Requirement ID | NTF-REL-01 |
| Actor / source | Tenant application |
| User outcome | Valid notification is not lost after acceptance |
| Scenario | Database or worker process fails after request submission |
| Measurement boundary | Durable acceptance to recoverable dispatch state |
| Target | To be agreed with product and operations |
| Workload | Peak requests/s, payload distribution, tenant mix |
| Dependencies | Database, queue, provider APIs |
| Failure behavior | No false acknowledgement; recover dispatch after restart |
| Verification | Fault-injection test plus reconciliation check |
| Owner | Notification platform team |
| Priority | Must / should / could, with rationale |

Keep unknowns visible. A requirement marked “TBD” with an owner and a decision date is safer than a precise-looking number invented to make a design document appear complete.

## 11. Review checklist

Before approving an HLD, check:

- Are functional capabilities separated from quality expectations?
- Are actors, system boundaries, and external dependencies explicit?
- Are quality scenarios concrete and measurable?
- Does every metric define its population, boundary, window, and exclusions?
- Are workload assumptions and peak factors visible?
- Can each major architecture decision be traced to a requirement?
- Are trade-offs and newly introduced risks documented?
- Are failure behaviors defined for critical dependencies?
- Are security, privacy, retention, and tenant isolation considered?
- Can the team verify the requirements with tests, telemetry, or operational exercises?

## 12. Exercises

1. Rewrite “the notification service must be reliable” as two quality-attribute scenarios: one for durable acceptance and one for provider delivery.
2. Define an SLI for delivery latency. Specify the start event, end event, eligible population, and treatment of invalid destinations.
3. A marketing tenant submits 100,000 messages in ten minutes. Explain two ways to prevent this workload from starving password-reset messages. State the fairness trade-off for each.
4. A provider times out after receiving a send request. Draw the state transitions needed to avoid blindly sending a duplicate.
5. Choose a 30-day retention policy. Identify the product, audit, privacy, storage, and deletion consequences.
6. For the 500,000-message backlog example, estimate drain time at 100, 250, and 500 messages/second. Then explain why the idealized calculation may be optimistic.

## Sources & credits

This lesson is an original educational explanation. The quality-attribute scenario technique, service-level terminology, and review frameworks are informed by the sources below; the notification-service requirements, numbers, tables, and architecture are illustrative teaching material.

- ISO/IEC, [ISO/IEC 25010:2023 — Product quality model](https://www.iso.org/standard/78176.html). The standard provides a quality-characteristics model for specifying and evaluating software product quality.
- Google, [Site Reliability Engineering — Service Level Objectives](https://sre.google/sre-book/service-level-objectives/). Reference for SLI/SLO concepts and reliability objectives.
- Google, [The Site Reliability Workbook — Implementing SLOs](https://sre.google/workbook/implementing-slos/). Practical guidance on defining and using objectives.
- AWS, [AWS Well-Architected Framework — The pillars](https://docs.aws.amazon.com/wellarchitected/latest/framework/the-pillars-of-the-framework.html). A cloud workload review framework covering operational excellence, security, reliability, performance efficiency, cost optimization, and sustainability.
- AWS, [Reliability pillar](https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/welcome.html). Guidance on designing and operating resilient workloads.

References were checked on 24 December 2026. The ISO standard's full text is not reproduced here; consult the official publication for normative detail.
