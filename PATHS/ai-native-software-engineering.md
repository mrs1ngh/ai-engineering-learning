# AI-Native Software Engineering

AI-native engineering is not “ask a chatbot to write the code.” It is a disciplined way to use models and coding agents throughout the software lifecycle while retaining human responsibility for correctness, security, architecture and maintainability.

## 1. Understand the repository first

Identify entry points, module boundaries, build and test commands, deployment path, data models, API contracts, configuration and security boundaries. Ask an assistant to explain a bounded area and cite files or symbols, then verify every claim against source. Do not trust an architecture summary generated without repository inspection.

## 2. Delegate bounded work

A useful task brief includes the user-visible problem, expected behavior, relevant files, constraints, acceptance criteria, required tests, non-goals, security/compatibility requirements and permitted actions.

Prefer small, reviewable changes over broad rewrites. Ask for a plan before risky refactors. Inspect the diff and understand every changed line before merging.

## 3. Apply AI across the development loop

| Activity | Useful assistance | Engineer's verification |
|---|---|---|
| Requirements | Find ambiguity and missing cases | Confirm with stakeholders |
| Design | Compare options and draft diagrams | Validate constraints and trade-offs |
| Implementation | Generate bounded code | Review semantics, security and conventions |
| Tests | Suggest edge cases and fixtures | Ensure tests assert requirements |
| Debugging | Form hypotheses from logs | Reproduce and isolate the cause |
| Refactoring | Identify duplication and propose steps | Preserve behavior and inspect the diff |
| Documentation | Draft API and operations docs | Verify against implementation |
| Review | Surface possible defects | Treat findings as hypotheses |

## 4. Protect the system

Generated code can introduce authorization flaws, injection, unsafe deserialization, secrets in prompts or logs, unbounded retries, resource exhaustion, dependency/license problems, weak tests or silent behavior changes.

Use least privilege, secret scanning, dependency review, static analysis, tests, code review and staged deployment. Do not send proprietary code or customer data to a model unless policy and approved tooling permit it.

## 5. Treat coding agents as privileged tools

For agents that edit files, execute commands, access networks or call external systems, scope filesystem/network access, use isolated worktrees or disposable environments for risky changes, keep credentials out of prompts, require approval for destructive or external actions, set time and cost limits, record tool calls, and validate artifacts before merge.

A model's decision to call a tool is not an authorization policy.

## 6. Measure the workflow

Compare conventional and AI-assisted approaches over multiple representative tasks. Measure time to reviewed, passing change; defects found; test quality; rework and reviewer effort; security findings; and maintainability. Record task mix, baseline, tool versions and method. Do not claim productivity gains from a single anecdote.

## 7. Exercise

In a small repository: map architecture with AI and verify it; reproduce an issue; require a failing test; delegate a minimal fix; inspect the diff; run relevant tests; independently verify security findings; and write a change record explaining what the model contributed and how it was checked.

The deliverable is the code change and its evidence—not the prompt transcript.

## Sources & credits

- OpenAI, [Codex documentation](https://developers.openai.com/codex/) — coding-agent workflows and configuration.
- OpenAI, [Agents SDK](https://openai.github.io/openai-agents-python/) — tool use, guardrails and tracing for agentic applications.
- NIST, [Secure Software Development Framework](https://csrc.nist.gov/Projects/ssdf) — secure development practices applicable to AI-assisted code.
- OWASP, [Top 10 for Large Language Model Applications](https://owasp.org/www-project-top-10-for-large-language-model-applications/) — risks in applications integrating LLMs.

Pin tool versions, understand data-handling policies, and evaluate the workflow rather than assuming a particular assistant is safe or effective.
