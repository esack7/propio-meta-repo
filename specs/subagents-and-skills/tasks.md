# Delivering Phase 13

Use the [delivery record](delivery.json) for slice order, dependencies, PRs, status and commit-specific evidence. The [requirements](requirements.md) define the criteria.

| Slice | Implementation and evidence |
| --- | --- |
| `invocation-state` | Move inline invocation state to the application boundary. Load v1–v4 snapshots and recovery fixtures. Round-trip legacy active and freshly recorded empty lists twice, checking their distinct restriction semantics, prompt content, stable IDs and clearing. Check the production import boundary. |
| `child-runtime` | Run and cancel one isolated child in agent-core. Use distinct parent, child and sibling markers. With the limit set to four, delegate on parent rounds two and three. Have the first child exhaust all four rounds and the second succeed on its fourth. Assert the parent receives both outcomes and finishes on its own fourth round. Exercise success on the last iteration and limit_reached with partial text kept private. Check bounded results, the shared nesting guard, cancellation before and during dispatch, and failure cleanup. |
| `permission-ceiling` | Enforce inherited tool policy and skill restrictions. Count dispatches for allow, ask, deny, absent approval, plan-file constraints and stale scopes. In each mode, check empty schema exposure and a direct discovery denial. With a nonempty scope and eligible deferred MCP tools, verify filtered discovery and selection. Exercise the child tool table, including managed job starts and parent job IDs, sibling state isolation, inline narrowing and operator channels present, absent and cancelled. |
| `child-tracing` | Link child traces to their initiating operations. Join actual trace records across two invocations. Exercise success, failure, cancellation, standard export and degraded tracing. |
| `task-tool` | Expose foreground delegation through the task tool. Inspect the registered delegation description and drive argument validation, result projection and permission admission. Verify task_create, task_list and task_update still operate on the parent list. |
| `forked-skills` | Execute forked skills from both invocation paths. Drive slash and model invocation through the shared child runtime. Check materialized arguments, source flags, inline compatibility, result delivery, child-local inline narrowing and nested-fork rejection. |
| `consumer-verification` | Verify packaged and CLI delegation workflows. Run the packed public consumer and compiled CLI against deterministic fixtures. Verify subsequent parent requests, restored state, denied-tool counters and exported trace linkage. Document the supported authoring contract. |

The task tool and forked skills both consume the child runtime result format and nesting guard. Their integrations can proceed independently once their prerequisites land. The final consumer check exercises both.

For each implementation PR, run the focused fixture and the repository checks for tests, TypeScript build, formatting and Fallow. Record exact-commit evidence. For the final slice, build and pack the candidate, install it in a clean consumer, and run the CLI and headless workflows against the same revision.
