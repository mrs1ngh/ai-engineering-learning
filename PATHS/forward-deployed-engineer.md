# From Software Engineer to Forward Deployed Engineer

A forward deployed engineer (FDE) works close to the environment where a customer or operational team uses a product. The role combines software engineering, systems integration, problem discovery, delivery, and sustained ownership. Job definitions vary; this guide describes shared capabilities, not a universal job description.

## 1. Turn an unclear workflow into a working system

Start by understanding who performs the work, what triggers it, which systems and data are involved, what exceptions occur, what is painful, what success means, which actions are permitted, and who will own the solution after handover.

Discovery should produce a problem statement, current-state process map, stakeholder map, acceptance criteria, data/integration inventory, risks and a scoped first release. Do not assume every repetitive task should be fully automated.

## 2. Build the engineering base

Develop practical fluency in a production language; APIs, webhooks, OAuth/OIDC and service accounts; SQL and data pipelines; networking, DNS, TLS and proxies; Linux, containers, cloud and CI/CD; logs, metrics, traces and incident response; least privilege, secrets and audit trails.

**Practice:** integrate two services through webhooks and a queue. Handle duplicate events, expired credentials, schema changes, rate limits and partial outages. Write an operator guide for each failure.

## 3. Learn discovery and process analysis

Interview users without leading them toward a preselected solution. Map the actual workflow, including workarounds and exceptions. Capture examples, volume, latency, exception rates, system ownership, data classification, access constraints and decision authority.

Write acceptance criteria that can be observed. For an invoice workflow, for example, every extracted field should be traceable to its source; schema and business rules should be validated; ambiguous values should go to a reviewer; duplicate submissions should not create duplicate records; and operators should be able to diagnose and safely retry failures. Set thresholds with stakeholders rather than inventing generic targets.

## 4. Integrate with customer systems

Learn identity providers, CRMs, ticketing, ERP, HR, finance and document systems; REST/GraphQL, webhooks, event streams and file exchange; pagination, rate limits, retries, idempotency and schema evolution; tenant configuration; residency, retention, audit and deletion.

Prefer supported, least-privilege interfaces. Avoid brittle browser automation or direct database access when an API exists. Document unavoidable workarounds and their maintenance owner.

## 5. Deliver AI systems with evidence

Use a disciplined lifecycle:
1. Prioritize the problem and determine whether AI is appropriate.
2. Discover the real process, data, permissions and exceptions.
3. Choose a deterministic workflow, model-assisted workflow or agent based on task needs.
4. Prototype the smallest end-to-end path with representative data.
5. Build evaluations with subject-matter experts and define acceptance criteria.
6. Harden permissions, validation, traces, retries, budgets and human review.
7. Run shadow mode beside the existing process.
8. Pilot with a limited group, rollback and escalation plan.
9. Monitor quality, latency, cost, adoption and incidents.
10. Transfer documentation, training, runbooks and named ownership.

A successful demo is not proof of production readiness.

## 6. Build communication skills

Practice discovery sessions, technical workshops, clear proposals, decision records, risk communication, user training, reproducible product feedback and separating customer-specific configuration from reusable product behavior. Explain both the technical system and the business process it changes.

## 7. Capstone: customer operations assistant

For a fictional company, integrate a ticketing platform and knowledge base. Build tenant-aware access, permission-filtered retrieval, a ticket summarizer with citations, read-only ticket lookup, and a draft-response tool that requires approval before sending. Add evaluation, shadow-mode comparison, pilot plan, monitoring, incident runbook, credential rotation and deletion procedure.

Deliver the discovery brief, process map, trust-boundary diagram, API contracts, permission matrix, evaluation report, limitations, deployment/rollback plan, runbook and training guide. Label the company and data fictional. Report only measurements actually collected.

## 8. Demonstrate readiness

A portfolio should show more than a chat interface: real or realistic integrations, least-privilege access, recovery from duplicate events and partial failure, discovery-to-acceptance artifacts, evaluation and operational evidence, deployment and handover documentation, and an explanation of what should become a reusable product feature.

## Sources & credits

These are examples of current practice and role expectations, not universal standards:
- Anthropic, [How Anthropic's engineers turn ideas into AI agents](https://claude.com/resources/articles/how-anthropics-engineers-turn-ideas-into-ai-agents) — customer deployment lifecycle, evaluation, shadow operation, launch and sustainment.
- Wipro, [Junior Forward Deployed Engineer role](https://careers.wipro.com/job/Junior-Forward-Deployed-Engineer/160017-en_US) — example responsibilities in integration, applied AI, monitoring and customer collaboration.
- OpenAI, [Evaluate agent workflows](https://developers.openai.com/api/docs/guides/agent-evals) — tracing and repeatable evaluation.
