# AI-Native Software Engineering

This path teaches engineers to use coding agents throughout the software lifecycle while retaining human responsibility for correctness, security, architecture, and maintainability.

## First practical lesson

[Map a Repository Before Delegating Work](./ai-native-software-engineering/001-repository-mapping-and-bounded-delegation.md) — verify repository structure, establish a test baseline, write bounded task briefs, scope agent permissions, and review changes.

## 1. Understand the repository first

Identify entry points, module boundaries, build and test commands, deployment path, data models, API contracts, configuration, and security boundaries. Ask an assistant to explain a bounded area and cite files or symbols, then verify every claim against source.

## 2. Delegate bounded work

A useful task brief includes the user-visible problem, expected behavior, relevant files, constraints, acceptance criteria, required tests, non-goals, security/compatibility requirements, and permitted actions.

Prefer small, reviewable changes over broad rewrites. Ask for a plan before risky refactors. Inspect the diff and understand every changed line before merging.

## 3. Apply AI across the development loop

| Activity | Useful assistance | Engineer's verification |
|---|---|---|
| Requirements | Find ambiguity and missing cases | Confirm with stakeholders |
| Design | Compare options and draft diagrams | Validate constraints and trade-offs |
| Implementation | Generate bounded code | Review semantics, security, conventions |
| Tests | Suggest edge cases and fixtures | Ensure tests assert requirements |
| Debugging | Form hypotheses from logs | Reproduce and isolate cause |
| Refactoring | Identify duplication and propose steps | Preserve behavior and inspect diff |
| Documentation | Draft API and operations docs | Verify against implementation |
| Review | Surface possible defects | Treat findings as hypotheses |

## 4. Protect the system

Generated code can introduce authorization flaws, injection, unsafe deserialization, secrets in prompts or logs, unbounded retries, resource exhaustion, dependency/license problems, weak tests, or silent behavior changes.

Use least privilege, secret scanning, dependency review, static analysis, tests, code review, and staged deployment. Do not send proprietary code or customer data to a model unless policy and approved tooling permit it.

## 5. Treat coding agents as privileged tools

For agents that edit files, execute commands, access networks, or call external systems, scope filesystem/network access, use isolated worktrees or disposable environments for risky changes, keep credentials out of prompts, require approval for destructive or external actions, set time and cost limits, record tool calls, and validate artifacts before merge.

A model's decision to call a tool is not an authorization policy.

## 6. Measure the workflow

Compare conventional and AI-assisted approaches over representative tasks. Measure time to reviewed, passing change; defects found; test quality; rework and reviewer effort; security findings; and maintainability. Record task mix, baseline, tool versions, and method. Do not claim productivity gains from a single anecdote.

## Sources & credits

- OpenAI, [Codex documentation](https://developers.openai.com/codex/).
- OpenAI, [Agents SDK](https://openai.github.io/openai-agents-python/).
- NIST, [Secure Software Development Framework](https://csrc.nist.gov/Projects/ssdf).
- OWASP, [Top 10 for Large Language Model Applications](https://owasp.org/www-project-top-10-for-large-language-model-applications/).

Pin tool versions, understand data-handling policies, and evaluate the workflow rather than assuming a particular assistant is safe or effective.
