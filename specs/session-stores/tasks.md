# Delivery slices

Each row is one planned PR in `propio-agent`. The [delivery record](delivery.json) owns status, ordering, criterion-specific checks and eventual commit evidence. Test paths there name the suites each slice will deliver or extend.

| Slice | Deliverable |
| --- | --- |
| `scoped-stores` | Introduce public snapshot, protocol log and trace contracts with scoped memory and file adapters. Run one parity suite against both, including isolation and a public consumer import. |
| `durable-history` | Bind the CLI file lifecycle to writer ownership, durable cursors and replay. Preserve the existing file layout and readers. Cover lock contention, legacy sessions, torn writes, replay fidelity and trace correlation. |
| `restore-checkpoint` | Restore context, mode, grants and queued input through a coherent checkpoint. Demonstrate subsequent model input and exercise kill/restart boundaries with counted tool calls. |
| `cli-resume` | Wire and document the two shell entry points, selection diagnostics and replay on startup. Demonstrate graceful exit and mid-turn recovery using the built CLI, alongside the existing slash commands. |

Keep each candidate's checks credential-free. Use the configured agent repository gates in addition to the focused suites. Integrate each predecessor before starting its dependent slice.
