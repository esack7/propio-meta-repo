# Delivering Phase 15

[Delivery record](delivery.json) owns slice order, dependencies, PRs and commit-specific evidence. [Requirements](requirements.md) defines each acceptance ID. [Design](design.md) explains the test boundaries.

| Slice | Review focus |
| --- | --- |
| registry-app | Replace the spike bootstrap with a standalone application entry point, locked public dependencies, explicit configuration, and a clean install on the minimum Node runtime using the built-in SQLite driver. |
| durable-sessions | Implement scoped storage, command receipts, turn checkpoints, recovery and writer exclusion. Prove atomic checkpoints, correlated recovery results and command retry behavior across real process restarts and failed writes. |
| http-replay | Expose commands, session reads and bounded streaming. Test committed-only delivery under append faults, indexed row/byte budgets, cursors, reconnect races, backpressure, isolation and idle expiry. |
| remote-approvals | Wire published provider, policy, tool and remote MCP APIs into the running service. Exercise denial, approval and recovery around remote effects. Inspect the published Ollama adapter’s request after both crash windows. |
| mcp-oauth | Implement owner/server/resource-scoped durable grants and the loopback browser callback. Test state validation, restart reuse and separate owner authorization with a local OAuth server. |
| web-chat | Deliver the served chat, pending requests, reattachment and trace/usage views. Check the browser dependency graph and drive real page closures and reconnection in Chromium. |
| consumer-evidence | Exercise the shipped start path from a clean checkout, document operator setup and recovery, and record package-by-package adoption against the exact tested server revision. |

For each slice, retain the command, result and relevant fixture at the reviewed commit. Re-run the integrated reconnect and restart scenarios at the final server revision. Use the Phase 14 release receipt for the package baseline and the server's own CI for independent adoption evidence.

[Closeout evidence and retained review observations](evidence/README.md) records the final CI artifact, verified delivery state and normal worktree cleanup.
