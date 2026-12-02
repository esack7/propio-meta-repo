# Delivering Phase 13

Use the [delivery record](delivery.json) for slice order, dependencies, PRs, status and commit-specific evidence. The [requirements](requirements.md) define the criteria.

| Slice | Implementation and evidence |
| --- | --- |
| `invocation-state` | Move inline invocation state to the application boundary. Use historical snapshot and recovery fixtures. Compare prompt rendering, invocation identity, clear and round-trip behavior. Check the production import boundary. |
| `child-runtime` | Run and cancel one isolated child in agent-core. Use a scripted provider with distinct parent, child and sibling sentinels. Cover cancellation before dispatch and during execution, bounded output and failure cleanup. |
| `permission-ceiling` | Enforce inherited tool policy and skill restrictions. Use dispatch counters for allow, ask, deny, missing approval, plan-file argument constraints, empty lists, deferred MCP tools and stale scopes. Check both schema exposure and execution. |
| `child-tracing` | Link child traces to their initiating operations. Join actual trace records across two invocations. Exercise success, failure, cancellation, standard export and degraded tracing. |
| `task-tool` | Expose foreground delegation through the task tool. Drive real tool registration, argument validation, result projection and permission admission. Verify task_create, task_list and task_update still operate on the parent list. |
| `forked-skills` | Execute forked skills from both invocation paths. Test slash-command and model invocation, materialized arguments, invocation flags, inline compatibility, summary delivery and nested-fork rejection. |
| `consumer-verification` | Verify packaged and CLI delegation workflows. Run the packed public consumer and compiled CLI against deterministic fixtures. Verify subsequent parent requests, restored state, denied-tool counters and exported trace linkage. Document the supported authoring contract. |

For each implementation PR, run the focused fixture and the repository checks for tests, TypeScript build, formatting and Fallow. Record exact-commit evidence. For the final slice, build and pack the candidate, install it in a clean consumer, and run the CLI and headless workflows against the same revision.
