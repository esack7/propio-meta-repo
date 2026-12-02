# Phase 13 · Subagents and skills

A user can invoke a skill with `context: fork`, and the model can delegate an explicit task. Each invocation runs in its own conversation, under the parent's permission ceiling, and returns a bounded result that the parent can use. This phase builds on the tool permissions and tools hardening phases. [Roadmap brief](../maturity-audit-roadmap/design.md#subagents-and-skills)

## Acceptance criteria

| ID | Observable behavior |
| --- | --- |
| `isolation` | A child starts with the delegated input and approved instructions in a fresh conversation. Only its bounded final result and status enter the parent conversation. |
| `lifecycle` | Cancelling the parent stops child work and pending approvals. A failed or interrupted child has one terminal outcome and recovery never replays its work. |
| `ceiling` | A child can dispatch only calls within the parent's effective scope and argument-level policy. Parent approval to delegate grants no child tool approval. |
| `allowlist` | Inline and forked skills apply allowed-tools as an intersection in every mode. Omission adds no restriction, an empty list permits zero tools, and listing a tool grants no approval. |
| `task` | The task tool delegates one explicit instruction to a foreground child. Existing conversation task-list tools retain their behavior. |
| `fork` | Both the user /skill command and the model skill tool execute a forked skill once, enforce invocation-source restrictions, and deliver the child result. |
| `lineage` | Every traced child run can be joined to its parent run and initiating operation, including failed and cancelled runs. Standard capture omits child content. |
| `boundary` | Production context code has no skill-record dependency. The application owns inline invocation records, prompt rendering and their persistence adapter. |
| `compatibility` | Historical session versions 1–4 and recovery data restore with the same inline prompt content, effective restrictions and stable invocation identities, subject to the documented allowlist change. |
| `workflow` | An installed package consumer and the CLI exercise delegation with a deterministic provider. The integrated workflow verifies isolation, permission enforcement and trace lineage. |

## Scope

Deliver the headless child-run contract, the CLI and tool integrations, the skill/context boundary migration, trace linkage and user-facing documentation in `propio-agent`. The proposed defaults are synchronous foreground execution, one delegation level, the parent's model and narrowing-only tool lists. Package splitting and publishing belong to Phase 14. [Design decisions](design.md)
