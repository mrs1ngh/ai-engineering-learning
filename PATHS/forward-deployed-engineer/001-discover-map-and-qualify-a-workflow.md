# FDE 001 — Discover, Map, and Qualify a Customer Workflow

## Why this comes first

An FDE does not begin by asking which model or framework to use. The first job is to understand a real workflow, find the expensive or error-prone part, and agree on what success means. The customer scenario here is fictional and illustrative.

## Outcomes

Run a discovery conversation, map an as-is process, separate symptoms from root causes, quantify a baseline, define a safe pilot, and produce implementation-ready artifacts.

## 1. Find the workflow behind the request

A stakeholder says: “We need an AI assistant to process supplier invoices.” That is a proposed solution, not a problem statement.

Ask:
- Who performs the work and who receives the outcome?
- What starts the process?
- Which systems and documents are involved?
- What decisions are made, and under which policies?
- What happens when information is missing or conflicting?
- Which steps require approval or segregation of duties?
- How are exceptions handled today?
- What is the impact of a wrong decision?

Do not assume every manual step should be automated. Some steps exist for legal, financial, safety, or audit controls.

## 2. Map the as-is process

```mermaid
flowchart TD
  A[Invoice arrives] --> B[Operator downloads attachment]
  B --> C[Read supplier and invoice fields]
  C --> D[Search ERP for purchase order]
  D --> E{Fields and PO match?}
  E -- Yes --> F[Enter draft in ERP]
  E -- No --> G[Route to exception queue]
  F --> H[Approver reviews]
  H --> I[Post invoice]
  G --> J[Request missing information]
  J --> C
```

For every step record actor, system, input, output, decision rule, wait time, active effort, failure modes, and evidence source. Distinguish measured values from estimates and recollections.

## 3. Quantify the baseline

| Measure | Illustrative placeholder | Evidence required |
|---|---:|---|
| Invoices per week | 2,000 | ERP export |
| Median handling time | 6 minutes | Time study or workflow logs |
| Exception rate | 12% | Categorized queue data |
| Rework rate | 4% | Audit or correction records |
| Approval wait | 1.5 days | Timestamp analysis |

These values are fictional, not customer results. A real report includes measurement window, sample size, definitions, data owner, and uncertainty. Do not confuse elapsed time with active human effort.

## 4. Identify the intervention boundary

Potential assistance: extract candidate fields, retrieve purchase orders and supplier records, compare values, explain mismatches with source locations, and prepare a draft ERP entry for human approval.

Keep high-impact actions behind explicit authorization and approval. A model confidence score is not business approval; successful extraction is not proof an invoice is legitimate.

## 5. Define acceptance before building

Agree criteria with the process owner:
- Required fields are extracted with source locations.
- Ambiguous documents go to a human.
- The system never posts an invoice without the existing approval control.
- Every draft links to its source document and ERP record.
- Unauthorized users cannot view another business unit's documents.
- The pilot reports field-level extraction quality, exception rate, review time, and override rate.

Choose thresholds after measuring baseline quality and error cost. Do not invent a universal accuracy target.

## 6. Plan a safe pilot

```mermaid
flowchart LR
  D[Discovery + baseline] --> P[Prototype on approved sample]
  P --> E[Offline evaluation]
  E --> S[Shadow mode: no writes]
  S --> H[Human-reviewed pilot]
  H --> R[Limited rollout]
  R --> M[Monitor + improve]
  M -->|regression or harm| B[Rollback / disable]
```

Use synthetic or approved historical data, evaluate against human-labeled examples, run in shadow mode, compare outputs without changing the system of record, then enable a narrow reviewed workflow. Define rollback and an owner before production exposure.

## 7. The discovery packet

- Problem statement and target users.
- As-is workflow and system inventory.
- Baseline measures with provenance and limitations.
- Pain points ranked by frequency, cost, and risk.
- Data classification and access constraints.
- Proposed to-be workflow, including human decisions.
- Acceptance criteria and evaluation plan.
- Integration dependencies, owners, and open questions.
- Pilot scope, rollback plan, and support responsibilities.

This is an engineering artifact, not just meeting notes. Another team should be able to challenge assumptions and begin implementation without guessing.

## 8. Practice exercise

Choose a workflow you can study ethically, such as expense reimbursement, support triage, or equipment requests. Interview a participant with permission; do not collect sensitive records unnecessarily.

Produce a problem brief, process map, decision/exception list, baseline measurement plan, proposed automation boundary, five acceptance criteria, and pilot/rollback plan. Ask a second person to review whether the map reflects reality.

## Sources & credits

The fictional workflow and diagrams are original teaching examples.

- Anthropic, [How engineers take agents from ideas to production](https://claude.com/resources/articles/how-anthropics-engineers-turn-ideas-into-ai-agents).
- UK Government, [Service Manual: Understand users and their needs](https://www.gov.uk/service-manual/user-research).
- Google, [People + AI Guidebook](https://pair.withgoogle.com/guidebook/).
- NIST, [AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework).

This is a learning framework, not a claim about a particular customer's workflow or a guarantee of automation value.
