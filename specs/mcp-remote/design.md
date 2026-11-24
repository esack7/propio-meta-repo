# Design for remote MCP

## Starting point

At Propio Agent commit `2372cb4`, the public `McpConnectionManager` keeps a runtime map on each instance. It already handles deadlines, paginated discovery, normalized tool names and call outcomes. Its transport and cleanup assume a stdio child. The CLI adapter in `src/mcp/manager.ts` owns config paths and executable tool adapters. The agent resolves the originating server from tool metadata for Phase 1 policy. Extend those boundaries. The installed MCP TypeScript SDK is pinned to 1.29.0.

## Transport and configuration

Keep existing command entries valid with no migration. Use the following shape for a remote entry, with filters optional. Preserve both variants when the existing CLI toggles a server in a mixed file.

```json
{
  "mcpServers": {
    "docs": {
      "transport": "streamable-http",
      "url": "https://docs.example.com/mcp",
      "tools": { "allow": ["search", "lookup"], "deny": ["lookup"] }
    }
  }
}
```

Validate the discriminated input before opening a connection. Reject ambiguous command/URL combinations, unsupported transports, embedded credentials and malformed filters. Use HTTPS for remote endpoints and support plain HTTP on loopback for local development. Give the CLI transport-specific details while preserving useful stdio fields and the existing naming and collision rules. Show a sanitized server identity in diagnostics.

Construct the SDK Streamable HTTP transport inside connection initialization. Keep protocol negotiation and session handling with the SDK. Share discovery and argument validation. Split disposal by transport so subprocess termination applies only to stdio. Invalidate stale connection generations across disable, reconnect and close. A lost connection during a tool call retains the existing unknown-completion semantics. [MCP transports](https://modelcontextprotocol.io/specification/2025-11-25/basic/transports)

## OAuth and owner scope

Bind each manager to one opaque owner at construction. The CLI supplies its local owner. A standalone consumer injects an owner and a credential store. Keep tokens, pending sign-ins, clients, session IDs and refresh coordination scoped to the owner and server. Existing stdio consumers can keep their current constructor calls.

Use the SDK OAuth client provider and Streamable HTTP challenge handling for discovery, authorization-code exchange with PKCE, and refresh. The CLI supplies browser interaction and a bounded loopback callback for explicit login. Bind the callback to its pending request and validate state before completing the exchange. Release the listener and transient state on completion, cancellation or timeout. On startup a server needing user interaction reports that it needs login while other servers continue. [MCP authorization](https://modelcontextprotocol.io/specification/2025-11-25/basic/authorization)

Key persisted grants and SDK registration data by owner, configured server and canonical resource endpoint. Bind them to the issuing authorization server and reset obsolete credentials when that binding changes. Scope pending verifiers to individual login attempts. Serialize refresh for a given grant, protect rotated tokens against stale updates, and prevent a late response from restoring a signed-out grant. The CLI adapter owns storage beneath its private application state with restrictive access and atomic updates. Exercise independent processes sharing a home. The public primitive takes injected operations and can run against an in-memory store.

Extend the existing `/mcp` command family with `/mcp login <server>` and `/mcp logout <server>`. Status explains when sign-in is needed. Logout clears local authorization for that owner and server. A fresh CLI uses stored credentials or reports that a new login is needed. Use a loopback OAuth fixture and an injected browser opener for automated proof.

## Tool selection and dispatch

Match allow/deny entries against exact remote tool names within the configured server. An absent allow list admits discovered tools, an empty allow list admits none, and deny wins on overlap. Build the model catalog, CLI list and execution lookup from the filtered descriptors. Recheck current eligibility at dispatch so a stale adapter cannot call a disabled or filtered tool. Keep the existing Phase 1 policy engine as the authority for allow, ask and deny at agent dispatch. Its server and exact-tool rules use the established normalized names. Document both controls with one example showing a discoverable tool that still requires approval.

## Verification

Use loopback MCP and authorization servers with counters for calls, login, refresh and close. Run the same protected endpoint under two owners simultaneously. Recreate the CLI adapter using the same temporary home, change the configured resource under the same alias, and exercise failed or cancelled login and sign-out during refresh. Check emitted diagnostics and persisted non-credential artifacts with synthetic token markers. Run the existing stdio, policy and public-boundary suites alongside the new focused suites. Each PR uses the normal factory repository checks. Slice-specific commands and merge dependencies are in the [delivery record](delivery.json).
