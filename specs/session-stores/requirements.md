# Resumable CLI sessions

An operator can exit Propio, reopen the same conversation from the shell, and keep working. A second application can supply storage for the same session APIs. Phase 8 builds on verified turn steering and tool rendering. Its implementation repository is `propio-agent`. [Roadmap brief](../maturity-audit-roadmap/design.md#session-stores) · [Phase 5 evidence](../chat-server-spike/findings.md)

## Acceptance criteria

| ID | Observable behavior |
| --- | --- |
| `store-parity` | A consumer using public exports can supply owner-scoped stores for conversation snapshots, numbered protocol events and traces. The same behavioral suite passes on memory and file adapters. Two owners using the same session ID can list, load, append and inspect only their own data. |
| `writer-exclusion` | Of two CLI processes opening one logical session for writing, exactly one succeeds. The loser reports the conflict before changing any session data. Other sessions remain writable. Both graceful exit and forced process death let a subsequent process acquire the session. |
| `durable-replay` | A fresh process reads protocol records strictly after a supplied cursor and appends from the last durable sequence. Rendering a recorded turn reproduces its text, tool display and approval history. Replay performs zero model requests, tool calls or live approval prompts. JSON fixtures preserve documented error fields, prompt-plan summaries and loss indicators. |
| `compatibility` | Existing workspace snapshots (CLI formats 1–4), recovery files, indexes, slash commands and trace inspection remain usable. A session predating protocol recording opens with its available history and a clear indication of replay coverage. |
| `restore-state` | Restart restores conversation context, mode, session permission grants and accepted but undelivered input in order. A subsequent model request contains the earlier user message and committed tool result. Delivered guidance stays in history once. A different session inherits none of these values. |
| `crash-recovery` | After a process is killed mid-turn, completed tool results remain available to the next model request exactly once. Recovery identifies interrupted or uncertain calls and never automatically executes them. Repeating recovery is safe. |
| `cli-resume` | From a fresh CLI process, `propio --continue` opens the latest resumable session in this workspace and `propio --resume <id>` selects a particular session. Missing, conflicting and invalid selections give actionable diagnostics. Startup without either flag and existing interactive session commands retain their documented behavior. |

## Scope

The CLI uses its current workspace-scoped file layout. Store selection and owner identity belong to the host application. Remote session access, attaching to a running turn, server implementation and package publication belong to later phases.
