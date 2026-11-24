# Phase 5 chat server spike

Exercise Propio as a second application, using the HTTP boundary and a real stdio MCP child. The output is a working local demonstration and a list of gaps observed while integrating the public APIs.

- Submit text from a bare browser page. Stream numbered session protocol records while the turn is running and answer the pending approval from that page. An approved call reaches the single MCP tool and its result reaches the final assistant message. A denial must suppress invocation.
- Run two overlapping turns in one server process. Distinguishable inputs and approvals must stay with their own conversation, event stream and tool connection. Completing or stopping one session must leave the other usable.
- Record what was tested, all internal imports, process-wide state accommodations and serialization losses. Give each observed gap an observable acceptance condition for a later phase. Describe any unexercised behavior as such.

Use in-memory storage and loopback HTTP. The agent is a read-only dependency. Production authentication, persistent storage, deployment and publication are outside Phase 5. [Roadmap](../maturity-audit-roadmap/design.md#chat-server-spike)
