# Phase 15 · Chat server

A single user can chat with a configured model, approve remote MCP tools, and return to the same conversation after closing the browser. The server owns the turn while the browser is disconnected. This application is the first independent consumer of the published headless packages alongside the CLI. [Roadmap](../maturity-audit-roadmap/design.md#chat-server) · [Phase 5 findings](../chat-server-spike/findings.md) · [Phase 14 release](../primitive-packages/evidence/registry-receipt/README.md)

## Scope

The confirmed implementation repository is [propio-server](repos.txt). Deliver a loopback HTTP service, same-origin web chat, server-managed persistence and remote Streamable HTTP MCP integration. Supply a documented way to run the actual application with a user-configured provider and MCP server, plus deterministic fixtures for CI. The service assigns an opaque owner and workspace at its boundary so future authentication can supply that identity.

Public hosting, authentication and tenancy, distributed execution, CLI changes, local file/shell tools, skills, and new package releases are outside this phase. Session deletion, archiving and server-specific long-context compaction are deferred. The published context package supplies the existing context behavior. The historical spike serves as evidence. Retire its source-download setup, stdio echo tool and demonstration runtime from the application path.

## Acceptance criteria

| ID | Observable outcome |
| --- | --- |
| registry | From the server checkout alone, a locked install builds and starts the app on its minimum supported Node version. Each direct import is declared and uses a public export. The production closure excludes the Propio CLI, skills and local tools. The browser consumes HTTP JSON and SSE with zero Propio runtime imports. |
| commands | A client creates or reopens a session, submits text, guides or interrupts a turn, and answers a pending request through the typed JSON protocol. Invalid input, busy turns and stale answers yield explicit results. Retrying a command cannot start a second turn or tool call. |
| isolation | Two interleaved sessions retain their own history, approvals and trace data. Addressing the wrong session rejects the answer. Injected stores, credentials and connection ownership pass a two-owner isolation test with the same logical IDs. |
| persistence | After restart, the server restores committed history, session policy and trace/usage data and continues the event sequence. Each interrupted tool call has one correlated result in restored context, carrying either the committed result or an explicit unknown outcome. Neither case repeats the call. CI inspects the next request from the published Ollama adapter. A second writer is refused. |
| stream | Replay and live SSE serve only committed records after a validated session cursor. An append fault fences the session and closes its streams. The failed record never reaches the browser and an identical retry causes no additional invocation. The browser applies each sequence once across the replay/live handoff. Malformed, future and expired cursors have distinct documented recovery behavior. |
| bounds | Indexed replay reads enforce row and encoded-byte limits before loading event payloads. Subscriber buffers stay bounded. A stalled reader cannot stall a turn or a second session. Idle expiry releases session resources while a running turn or pending approval remains reachable. |
| remote-tools | The actual server uses the published MCP manager with an operator-configured HTTP endpoint and the public policy/tool path. Denial invokes nothing. An approved request executes once and returns its result to the model. |
| mcp-oauth | A browser authorizes a protected MCP endpoint through a loopback callback. A fresh connection after server restart reuses the saved grant without another login. A second owner addressing the same server and resource must authorize independently. |
| browser | In Chromium, close the last chat page during an active turn and reopen the same session. The page reconstructs the transcript and live state, including a pending approval. Resolving it delivers one tool result and one final answer. Also exercise a transient stream drop with the page open. |
| views | The browser displays the transcript, tool and approval status, scoped trace detail and usage. Reopening restores the same totals and trace relationships. Missing usage is distinguishable from zero. Private credentials never appear in served data. |
| adoption | Standalone CI exercises the shipped application with the published Ollama adapter, a deterministic loopback model endpoint and real remote MCP transport. Record the server commit, locked versions and behavioral evidence for each primitive actually used. Skills and local tools retain their Phase 14 maturity. |

[Design and test scenarios](design.md) · [Slice plan](delivery.json)
