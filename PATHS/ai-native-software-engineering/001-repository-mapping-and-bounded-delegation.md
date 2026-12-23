# AI-Native Engineering 001 — Map a Repository Before Delegating Work

## Why this comes first

Coding agents are most useful when they operate inside a system whose boundaries and expectations are understood. Asking an agent to “improve this codebase” without a map, constraints, or acceptance criteria invites broad, hard-to-review changes.

This lesson teaches a repeatable workflow for using AI to understand an unfamiliar repository and delegate one bounded change safely.

## Learning outcomes

You will produce a verified repository map, write a scoped task brief, establish a test baseline, delegate a small change, review the diff, and preserve evidence of correctness.

## 1. Build the repository map

Start by identifying:
- Language, runtime, package manager, and build commands.
- Application entry points and deployment artifacts.
- Module boundaries and dependency direction.
- API contracts, schemas, and database migrations.
- Test layers and how to run them.
- Configuration, secrets, and external services.
- Authentication, authorization, and sensitive-data boundaries.
- CI checks and release process.

Ask an assistant to summarize a specific directory or trace a request path, but require file paths and symbols as evidence. Open those files yourself. A generated architecture summary is a hypothesis until verified against source.

## 2. Establish a baseline before editing

Run the documented formatter, linter, type checker, and tests where practical. Record:
- Exact commands and tool versions.
- Which checks passed.
- Which checks failed before the change.
- Whether the test environment requires external services.
- Any unrelated working-tree changes.

Do not claim a baseline is green if some tests could not run. A pre-existing failure must not be misattributed to your change.

## 3. Write a bounded task brief

A good delegation brief contains:

| Field | Example |
|---|---|
| Problem | Invalid page size causes an unhandled server error |
| Expected behavior | Reject values outside the documented range with a client error |
| Scope | Pagination validation in the item-list endpoint |
| Constraints | Preserve existing response format and API compatibility |
| Acceptance | Boundary tests for minimum, maximum, zero, negative, and malformed values |
| Non-goals | No database or routing refactor |
| Permissions | Read source and tests; edit scoped files; no network, secrets, deploy, or destructive commands |

Ask for a plan before implementation if the change crosses modules, changes data, or touches security-sensitive code.

## 4. Keep the loop small

```mermaid
flowchart TD
  A[Understand repository] --> B[Verify relevant source]
  B --> C[Run baseline checks]
  C --> D[Write bounded task + acceptance]
  D --> E[Agent proposes plan]
  E --> F[Review plan and permissions]
  F --> G[Implement small change]
  G --> H[Inspect complete diff]
  H --> I[Run targeted tests]
  I --> J[Run broader checks]
  J --> K[Human approves merge]
```

Do not let the agent approve its own work. Test output, source review, and runtime evidence are separate from the agent's claim that the task is complete.

## 5. Review the diff as a maintainer

Look for:
- Changes outside the stated scope.
- New dependencies or license implications.
- Authorization checks removed or bypassed.
- Secrets, customer data, or sensitive logs.
- Unbounded loops, retries, file access, or network access.
- Tests that merely mirror implementation instead of asserting behavior.
- Public API or schema changes.
- Error handling that hides failures.
- Documentation that no longer matches the code.

Understand every changed line before merging. If you cannot explain a change, narrow it or rewrite it.

## 6. Give agents least privilege

For a read-only exploration task, do not grant write access. For a scoped code change, limit writable paths where the environment supports it. Use an isolated worktree or disposable environment for risky commands. Keep credentials out of prompts and tool output. Require explicit human approval for deployment, destructive operations, external messages, data export, or production changes.

A prompt is not a security boundary. Enforce permissions in the execution environment.

## 7. Practical exercise

In a small open-source repository:
1. Produce a repository map with evidence links to files.
2. Run and record the baseline checks.
3. Select one bug with a narrow reproduction.
4. Ask an assistant to propose a plan and tests.
5. Review the plan before granting edit permission.
6. Implement the smallest fix.
7. Inspect the complete diff and run tests.
8. Write a change record: model/tool contribution, human decisions, checks performed, failures remaining, and merge decision.

## 8. Questions

1. Why is a repository summary without file evidence unreliable?
2. Why must the test baseline be recorded before editing?
3. What makes a task brief bounded?
4. Why is agent approval not equivalent to code review?
5. Which permissions should be withheld from an agent editing application code?

## Sources & credits

Original workflow and examples. These references inform secure development and AI coding-agent use:

- OpenAI, [Codex documentation](https://developers.openai.com/codex/).
- NIST, [Secure Software Development Framework](https://csrc.nist.gov/Projects/ssdf).
- OWASP, [Top 10 for Large Language Model Applications](https://owasp.org/www-project-top-10-for-large-language-model-applications/).
- GitHub, [Responsible use of GitHub Copilot coding agent](https://docs.github.com/en/copilot/responsible-use/copilot-coding-agent).

Tool capabilities and permission models vary. Apply the controls supported by the actual environment and review its current documentation.
