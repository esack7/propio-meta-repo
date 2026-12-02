# Delivering Phase 15

[Delivery record](delivery.json) owns slice order, dependencies, PRs and commit-specific evidence. [Requirements](requirements.md) defines each acceptance ID. [Design](design.md) explains the test boundaries.

| Slice | Review focus |
| --- | --- |
| registry-app | Replace the spike bootstrap with a standalone application entry point, locked public dependencies, explicit configuration, and clean-install CI. |
| durable-sessions | Implement scoped storage, command receipts, turn checkpoints, recovery and writer exclusion. Exercise real process restarts and failed writes. |
| http-replay | Expose commands, session reads and bounded streaming. Cover cursors, reconnect races, backpressure, isolation and idle expiry. |
| remote-approvals | Wire published provider, policy, tool and remote MCP APIs into the running service. Exercise denial, approval, owner isolation, credential reuse and recovery around remote effects. |
| web-chat | Deliver the served chat, pending requests, reattachment and trace/usage views. Drive real page closures and reconnection in Chromium. |
| consumer-evidence | Exercise the shipped start path from a clean checkout, document operator setup and recovery, and record package-by-package adoption against the exact tested server revision. |

For each slice, retain the command, result and relevant fixture at the reviewed commit. Re-run the integrated reconnect and restart scenarios at the final server revision. Use the Phase 14 release receipt for the package baseline and the server's own CI for independent adoption evidence.
