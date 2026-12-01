# Delivering Phase 11

[delivery.json](delivery.json) owns slice order, dependencies, checks and commit-specific evidence. [Requirements](requirements.md) define acceptance and the [design](design.md) describes the implementation and risk fixtures.

| Proposed PR | Deliverable | Acceptance |
| --- | --- | --- |
| `tool-boundary` | Separate the registry from local tool implementations. | boundary, configuration |
| `ordered-execution` | Run independent calls together and preserve ordered results. | scheduling, interruption |
| `web-fetch` | Fetch bounded web content under network policy. | fetch |
| `session-tasks` | Manage a task list within a conversation. | tasks |
| `operator-question` | Ask and answer a question through the session protocol. | questions |
| `background-bash` | Start, inspect and stop session-owned processes. | jobs, cleanup |
| `workspace-rewind` | Preview and restore the previous turn’s workspace changes. | rewind, rewind-integrity |

Begin with the import boundary and packed compatibility fixture. The scheduler then supplies ordered delivery and interruption behavior for the new tools. Verify background job ownership before rewind so the CLI can detect an active writer. Each named focused suite in the delivery record is a planned implementation deliverable. Include user-facing help and examples in the slice that introduces each feature.

Before handoff, exercise each feature through its production entry point and record results at the reviewed commit. Run the repository checks and compare live and replay behavior where calls emit events. Use the delivery record to verify every slice before closeout.
