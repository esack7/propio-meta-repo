# Phase 13 · Subagents and skills

A user can invoke a skill with `context: fork`, and the model can delegate an explicit task. Each invocation runs in its own conversation, under the parent's permission ceiling, and returns a bounded result that the parent can use. This phase builds on the tool permissions and tools hardening phases. [Roadmap brief](../maturity-audit-roadmap/design.md#subagents-and-skills)

## Acceptance criteria

| ID | Observable behavior |
| --- | --- |
| `isolation` | A child starts with the delegated input and approved instructions in a fresh conversation. Only its bounded final result and status enter the parent conversation. |
| `lifecycle` | Each child starts with its own counter and the configured iteration limit. The parent counts the round that requests delegation and retains its remaining rounds. A child that exhausts its limit before a final answer returns its run ID, limit_reached and a bounded diagnostic. Parent cancellation stops child work and pending interactions. Each child terminates once and recovery never replays its work. |
| `ceiling` | Child calls obey the parent's scope and argument-level policy. Foreground bash obeys that policy and managed job operations are denied. Task lists, MCP selections and inline skill state are child-local. Operator questions use a child-scoped channel or return unavailable. Delegation approval and operator answers grant no child tool approval. |
| `allowlist` | Inline and forked skills narrow the effective tool set in every mode. Omission adds no restriction. A fresh explicit empty list exposes zero schemas and denies every call, including MCP discovery. Nonempty scopes preserve discovery over eligible deferred tools. Listing or selecting a tool grants no approval. |
| `task` | The task tool delegates one explicit instruction to a foreground child. Existing conversation task-list tools retain their behavior. |
| `fork` | Both the user /skill command and the model skill tool execute a forked skill once, enforce invocation-source restrictions, and deliver the child result. |
| `lineage` | Every traced child run can be joined to its parent run and initiating operation, including failed and cancelled runs. Standard capture omits child content. |
| `boundary` | Production context code has no skill-record dependency. The application owns inline invocation records, prompt rendering and their persistence adapter. |
| `compatibility` | Versions 1–4 and legacy recovery data retain inline prompt content and stable invocation identities. An active legacy empty list adds no restriction. A fresh explicit empty list permits zero tools. Both meanings survive save and restore. |
| `workflow` | An installed package consumer and the CLI exercise delegation with a deterministic provider. The integrated workflow verifies isolation, permission enforcement and trace lineage. |

## Scope

Deliver the headless child-run contract, the CLI and tool integrations, the skill/context boundary migration, trace linkage and user-facing documentation in `propio-agent`. The proposed defaults are synchronous foreground execution, one delegation level, the parent's model and narrowing-only tool lists. Package splitting and publishing belong to Phase 14. [Design decisions](design.md)
