# Delivering Phase 11

[delivery.json](delivery.json) owns slice order, dependencies, checks and commit-specific evidence. [Requirements](requirements.md) define acceptance and the [design](design.md) describes the implementation and risk fixtures.

## Completion receipt

Factory completed Phase 11 on 2026-11-30. All seven slices and eleven criteria are verified in the delivery record, with exact reviewed-head and merge evidence for PRs #142–#148. The final integrated commit is `9a8229a08d5aabd04d14cbdff2314fba954fe797`. Its [main-build run](https://github.com/esack7/propio-agent/actions/runs/46602124961) passed before normal worktree removal. Branches and review history are retained.

The final candidate passed 195 suites, 3,358 tests and 65 snapshots, including 71 focused rewind tests, plus build, formatting and Fallow. The owner authorized a fresh twelve-round budget for rewind after round 12; approval arrived at round 24. Reviewer observations remain in the delivery record. Rewind can report incomplete coverage under storage limits or when safe removal cannot be established, and external concurrent writers remain a documented limitation.

## Slice plan

| Slice | Deliverable | Acceptance |
| --- | --- | --- |
| `tool-boundary` | Separate the registry from local tool implementations. | boundary, configuration |
| `ordered-execution` | Run independent calls together and preserve ordered results. | scheduling, interruption |
| `web-fetch` | Fetch bounded web content under network policy. | fetch |
| `session-tasks` | Manage a task list within a conversation. | tasks |
| `operator-question` | Ask and answer a question through the session protocol. | questions |
| `background-bash` | Start, inspect and stop session-owned processes with explicit lifetime and bounded output. | jobs, cleanup |
| `workspace-rewind` | Capture private session checkpoints by default, enforce retention bounds, and preview and restore workspace changes. | rewind, rewind-integrity |

Begin with the import boundary and packed compatibility fixture. The scheduler then supplies ordered delivery and interruption behavior for the new tools. Verify background job ownership and session switching before rewind. The rewind slice includes shared configuration wiring, private session storage, cross-turn reuse, resume, eviction and visible incomplete coverage. Each named focused suite in the delivery record is a planned implementation deliverable. Include user-facing help and examples in the slice that introduces each feature.

Before handoff, exercise each feature through its production entry point and record results at the reviewed commit. Run the repository checks and compare live and replay behavior where calls emit events. Use the delivery record to verify every slice before closeout.
