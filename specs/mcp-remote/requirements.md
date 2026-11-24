# Remote MCP for Propio Agent

An operator can add a remote MCP server to Propio, sign in once, and use its permitted tools in later CLI sessions. A second consumer can use the same MCP primitive with its own owner scope and credential store. Phase 7 builds on verified Phase 1 tool permissions. [Roadmap](../maturity-audit-roadmap/design.md#mcp-remote) · [Phase 1 evidence](../tool-permissions/delivery.json)

## Acceptance criteria

| ID | Observable behavior |
| --- | --- |
| `http` | From one configuration, connect a Streamable HTTP server and a legacy stdio server. Discover and call a tool on each. Disabling, disconnecting or timing out the HTTP server releases its resources and leaves the stdio server callable. A tool call whose outcome is unknown is never replayed automatically. |
| `compatibility` | Existing command-based entries, enable/disable persistence, tool names, timeouts and stdio cleanup still work. Invalid or ambiguous entries fail validation before connection. Importing or constructing the public MCP primitive requires no filesystem, browser or network access. |
| `isolation` | Two owners in one process connect to the same protected server with distinct credentials and connection state. Closing one manager or clearing its credentials leaves the other owner's session usable. Reusing a server alias for a different endpoint cannot reuse the old authorization. |
| `oauth` | An operator explicitly signs in to a protected endpoint. A fresh CLI session using the same home reconnects without another login while a usable grant exists, including when the access token needs refreshing. Cancelled, rejected or expired authorization gives a recoverable server status. Non-interactive use never waits for browser input. |
| `credentials` | The CLI saves reusable authorization in an owner-private store. Tokens, authorization codes and PKCE verifiers stay out of MCP configuration, tool schemas, user-facing errors, logs and traces. Local sign-out clears the selected authorization and connection. Concurrent updates preserve unrelated entries. |
| `tool-controls` | Per-server filters select which tools are discoverable and callable. Phase 1 permission rules independently decide whether Propio can dispatch a selected call. A local server's call counter proves that filtered, denied and unapproved calls never arrive, while an approved call reaches only the selected server. |

## Scope

Delivery is confined to `propio-agent`. It covers remote **tools**, configuration, operator login, credential reuse and CLI diagnostics. Chat-server authentication and tenancy belong to the future server. Resources, prompts, project-scoped server discovery and deferred schemas belong to Phase 12. Tests use disposable loopback servers, synthetic grants and temporary homes.
