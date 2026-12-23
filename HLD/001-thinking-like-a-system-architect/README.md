# HLD: From Requirements to Architecture

**A practical way to think before drawing boxes.**

An architecture diagram is an output. High-Level Design (HLD) is the reasoning that produces it: what the system must do, which constraints matter, what responsibilities need to exist, how information moves, and which trade-offs are acceptable.

This lesson uses a URL-shortening service as a worked example. The numbers and architecture are illustrative teaching assumptions, not claims about a real product.

## 1. Start with the problem, not the technology

Write functional requirements first:
- Accept a long URL and return a short code.
- Redirect a visitor when a short code is opened.
- Handle malformed, unknown, and expired links.
- Support an optional expiry policy.

Then identify quality attributes: redirect latency, availability, durability, security, abuse resistance, cost, and operability. Make vague terms measurable where possible. "Fast" is not a useful requirement until the percentile, workload, measurement point, and target are stated.

## 2. Turn constraints into design inputs

Record expected average and peak traffic, data growth, retention, geography, privacy requirements, budget, team size, existing infrastructure, and delivery constraints. Label assumptions explicitly. An estimate is not a fact.

For an illustrative workload of 10 million redirects per day:

`10,000,000 / 86,400 ≈ 116 redirects/second` on average.

If peak traffic is assumed to be five times the average, plan around roughly 580 redirects/second. That multiplier is an exercise assumption, not a universal rule.

If one million records are created daily and each raw record averages 500 bytes, raw growth is about 500 MB/day, or 183 GB/year. Indexes, replicas, backups, metadata, and retention increase the actual footprint.

## 3. Define the system boundary

A possible application boundary includes:
- **API edge:** TLS termination, routing, request limits, and coarse abuse controls.
- **URL service:** validation, short-code creation, and expiry rules.
- **Mapping store:** durable source of truth.
- **Cache:** acceleration for popular reads, not the source of truth.
- **Event queue and analytics consumer:** asynchronous click processing.

The browser, public DNS, and third-party identity provider are external dependencies. External does not mean irrelevant: define timeouts, failure handling, and ownership.

## 4. Walk the critical flows

### Create
1. Client submits a long URL and optional expiry.
2. Edge applies request limits and routes the call.
3. URL service validates input and generates a short code.
4. Mapping is committed to durable storage.
5. API returns the short URL after the write succeeds.

### Redirect
1. Visitor requests a short code.
2. Redirect handler checks the cache.
3. On a miss, it reads the mapping store.
4. It checks expiry and status, then returns the redirect.
5. It emits an analytics event asynchronously.

Analytics should not accidentally become a dependency of the redirect response. Decide what happens when the queue is unavailable: buffer, drop with a metric, or apply backpressure.

## 5. Architecture at a glance

```mermaid
flowchart LR
  U[Browser / Client] --> E[API Edge]
  E --> S[URL Service]
  S --> DB[(Mapping Store)]
  U --> R[Redirect Handler]
  R --> C[(Cache)]
  C -->|miss| DB
  R --> Q[Event Queue]
  Q --> A[Analytics Consumer]
  A --> D[(Analytics Store)]
```

The diagram is a teaching model, not a prescription. A small product may combine URL creation and redirect handling in one deployable service.

## 6. Make trade-offs explicit

| Choice | Benefit | Cost or risk |
|---|---|---|
| Cache hot mappings | Faster repeated reads | Invalidation, staleness, extra operations |
| Async analytics | Keeps redirect path short | Delayed or duplicate events |
| Split into services | Independent scaling and ownership | Network failures and operational overhead |
| Multi-region writes | Potential locality and resilience | Replication lag, conflicts, higher cost |

A modular monolith can be the right starting point. Split services when independent scaling, isolation, ownership, or deployment cadence justifies the operational cost.

## 7. Production concerns

Consider timeouts, bounded retries with jitter, cache-miss storms, observability, backup restoration, URL validation, dangerous redirect schemes, rate limits, privacy, and retention. A design is not complete merely because its happy path works.

## 8. HLD review checklist

- Are users, use cases, scope, and constraints clear?
- Are quality attributes measurable or explicitly open?
- Are assumptions and capacity estimates visible?
- Are boundaries, components, and external dependencies identified?
- Are critical read and write flows understandable?
- Are data ownership, consistency, and retention clear?
- Are failure behavior, security, and observability addressed?
- Are important decisions accompanied by alternatives and trade-offs?

**The test:** if the diagram disappeared, could you still explain why the system is shaped this way? If not, the design reasoning is not finished.

## Downloads
- [Detailed PDF guide](./guide.pdf)
- [Visual teaching slides](./visual-slides.pdf)
- [Sources and credits](./SOURCES.md)
