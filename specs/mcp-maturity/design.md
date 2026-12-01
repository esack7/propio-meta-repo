# Phase 12 design

## Baseline and protocol

Planning uses `propio-agent` at `9a8229a08d5aabd04d14cbdff2314fba954fe797`, after refreshing its reference clone. Phases 7 and 10 supply remote transport, owner-scoped OAuth, tool filters, permission enforcement and the shared settings loader. Phase 11 supplies bounded tool scheduling, protocol questions and reusable tool entry points. Carry forward the connection-context and result-fidelity checks from the [server spike](../chat-server-spike/findings.md).

The pinned MCP SDK is 1.29.0. Its installed source advertises protocol 2025-11-25 and older revisions. Plan against its negotiated capabilities and existing client methods. Implementation must verify that the installed lockfile matches this baseline. Protocol changes that require a newer SDK need an explicit compatibility assessment before adoption. The official revision pages describe paginated tools, resources and prompts and their capability-dependent notifications. A newer protocol revision changes notification subscription semantics, so capability negotiation must govern the handlers. [Tools](https://modelcontextprotocol.io/specification/2025-11-25/server/tools) · [Resources](https://modelcontextprotocol.io/specification/2025-11-25/server/resources) · [Prompts](https://modelcontextprotocol.io/specification/2025-11-25/server/prompts) · [Later revision changes](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/docs/specification/2026-07-28/changelog.mdx)

Today `connectionManager.ts` paginates tools at connection time, formats media as placeholder text and does not expose resource or prompt operations. `manager.ts` caches tool adapters by catalog version. `Agent.getMergedToolSchemas` includes every connected tool on each request. `configurationSources.ts` reads only the user MCP file and project settings reject `mcp`.

## Explicit connection context

Extend the reusable connection options with a host-supplied per-server execution context. Resolve relative `cwd` against the declaring configuration file once. Project cwd must remain inside the fixed canonical workspace, including through symlinks. The reusable primitive receives absolute cwd and an explicit base environment and never discovers home, cwd or ambient environment itself. The CLI composes its documented executable-search/runtime environment and explicit server env overrides, preserving valid existing user stdio configurations. Two managers with conflicting parent defaults must reach their own directories and environment sentinels without mutating `process.env` or changing the host cwd.

Trust review names environment keys and the environment inheritance policy. Project entries support explicit literal non-secret values initially. User-owned environment overrides can supply credentials. Credential substitution syntax needs its own validation and disclosure before introduction. Never echo values in provenance, startup errors, approval text or standard traces. Sandbox context uses the existing fixed workspace mapping and filtered settings view. Project stdio servers receive only container-visible paths and environment. An unavailable path or host-only credential source gives an actionable error before spawning.

## Result contract

Keep the existing public text projection and add a typed, JSON-serializable representation for content blocks, structured output and conversion losses. Preserve text, MIME type, URI, structured JSON and available image/audio/blob bytes in the reusable MCP response. A text-only tool or model adapter reports loss explicitly when it substitutes a media description, truncates or omits a block. Retain the remote error flag and request outcome. Resource links stay references until explicitly read.

Bound response sizes and diagnostic projections using injected limits, with explicit oversize outcomes. Cancellation, protocol errors and unknown-completion calls retain existing cleanup and no-replay behavior. Private payloads follow existing full-capture and output-storage rules. Numbered replay retains the observable projection and loss metadata, with additive session parsing for older snapshots.

## Project sources and precedence

Add `mcp: { mcpServers: { ... } }` to the tracked `<workspace>/.propio/settings.json`. Reuse the existing server-entry schema and shared configuration loader, extending it with cwd and scoped origin metadata. Validate each present source before activation. Existing user `~/.propio/mcp.json` stays supported. Merge distinct server names. A user definition of the same logical name wins as a whole entry, avoiding a partial mix of command, args, environment, endpoint and filters. Reject distinct names that normalize to the same callable identity. Show both origins and the winning entry through `/mcp get`.

Project server enable/disable choices are saved as workspace-scoped user overrides, keyed to the exact project definition. `/mcp enable` cannot silently activate an untrusted project definition. Project files remain read-only to CLI persistence. Existing user-server toggles update only their user source. Project config cannot add permission grants or credentials. Settings provenance records effective non-secret identity and logical sources, with env values excluded. Activation state is a separate user-owned fact.

The loader initially parses project definitions into inactive records. Activate discovery only after the trust path is implemented. A malformed project file stops operational startup before a provider request or MCP child. Help, version and offline trace keep their existing independent startup paths.

## Project activation

Before a project definition starts a child or connects to an endpoint, require an explicit operator trust decision for that definition. Show source, canonical workspace, transport, command/args or endpoint, cwd, environment keys, and filters using safe terminal rendering. Store trust through an injected owner-scoped interface. The CLI provides private persistence keyed by canonical workspace and a versioned definition fingerprint. Canonical source identity and effective execution fields bind the grant. A changed command, cwd, args, endpoint, env configuration or filters requires renewed trust. Never publish a credential-derived digest in settings fingerprints or traces.

Expose `/mcp trust <server>` and `/mcp untrust <server>` with one-time and persisted activation choices. A pending/untrusted server is visible in `/mcp list` and contributes no tools, resources or prompts. Noninteractive startup does not wait for a prompt and can activate only a matching existing grant or an explicit caller-provided trust decision. Denial or revocation disconnects that definition and invalidates outstanding discovery results. Trust authorizes the connection. Each later tool/resource operation still goes through current policy. Existing user-defined server activation remains compatible.

Test grant invalidation after a checkout changes, replacement through a symlink, restart reuse, revocation while connecting, and two independent workspaces/owners sharing a server alias. Treat content changes during approval as a new definition and revalidate before launch. Browser login remains explicit and separate from project trust.

## Live catalogs

Register notification handlers according to negotiated capabilities on the active connection generation. Coalesce a burst to at most one refresh plus one follow-up when another invalidation arrives during refresh. Fetch all pages under existing connection/request deadlines, with bounded item counts and response bytes, detection of repeated cursors and stable name ordering. Publish an immutable catalog atomically after successful validation. A failed refresh marks the catalog stale and blocks new affected invocations until refresh or reconnect succeeds. It must not replace a usable unrelated server's catalog.

On refresh, reapply filters, invalidate changed schema validators and executable adapters, and advance a catalog revision. A removed tool becomes uncallable before the next model request. Validate queued calls against the current revision before dispatch and reevaluate policy when the target changes during an approval. An already dispatched call may finish using its pinned connection and descriptor, and reports that identity. Stale notifications and refresh responses from closed or replaced connections cannot repopulate catalogs. None of this automatically replays a call.

## Resources and prompts

Add reusable, owner-scoped APIs for paginated resource listing, resource templates, resource reads, prompt listing and prompt retrieval with string arguments. Expose unsupported capabilities as structured unavailable results. Use the selected server to resolve URIs, including resource-template URIs. A resource URI is passed to that server. The CLI never dereferences it as a local path or arbitrary HTTP destination itself. Reuse the typed result representation and explicit loss handling.

Provide `/mcp resources <server>`, `/mcp read <server> <uri>`, `/mcp prompts <server>`, and `/mcp prompt <server> <name> [arguments-json]`. Listing displays bounded metadata. A read/get displays a safely escaped preview. The operator may explicitly choose to add the returned content to the conversation. Prompt arguments validate before the request, and required arguments are shown when missing. Treat inserted resource/prompt content as attributed external context with user authority. Server messages cannot replace system instructions or grant tool permissions. Save/replay displays the retained content without refetching. Prompts remain explicitly user-invoked.

For model-selected resources, add narrowly scoped resource listing/read tools routed through the same server identity and policy as CLI operations. Treat remote reads/get requests conservatively as external operations. Catalog metadata inspection is restricted to activated, selected servers. Tool filters continue to govern tools and never implicitly authorize resource reads. Extend rule targeting with explicit operation identities for resource read and prompt retrieval so consent is auditable. Session grants and denials use current owner/session scope. Commands initiated directly by the operator carry that actor, preserve deny constraints and do not create an additional activation grant.

Subscribe to resource/prompt list-change notifications where negotiated. Resource content subscriptions and automatic resource refresh are a later extension. This phase lists templates and reads concrete URIs, including manually supplied resolved template URIs.

## Deferred tool schemas

This is host-side prompt exposure. MCP tools/list still transfers the server's full descriptors into a host catalog. The model receives full eligible schemas eagerly while their UTF-8 serialized total is at or below a proposed 32 KiB MCP-schema budget. Above it, expose a small local discovery tool and the selected active schemas. Keep built-in local tools outside that MCP budget. Discovery searches names/descriptions deterministically, pages bounded results, and returns only allowed tools from activated connections. It does not copy the entire name/description catalog into the prompt.

A discovery selection loads the exact schema from the current catalog, and makes the selected tool callable on the next model step. No permissive placeholder schema is used. Apply current schema validation and authorization at dispatch, including for a guessed name. A stale revision returns an explicit refresh-needed result. Loading a schema grants no execution permission. Calls to filtered, revoked or unactivated tools cannot reach the server.

Propose a user-owned `runtime.mcpSchemaBudgetBytes` setting with default 32768 and positive integer validation. Keep an active set bounded by serialized bytes, with least-recently-used eviction between model steps and deterministic tie-breaking. Pin schemas used in the current dispatched batch. When one schema exceeds the entire budget, return a clear oversize/discovery result explaining the configurable limit. Do not silently drop required properties or exceed the budget. Reset the active set when a session changes. Removed tools and changed schemas invalidate selected entries. Stable sorted exposure preserves the Phase 9 prompt-prefix behavior when selection is unchanged.

Validate the normal Agent request path with 500 generated MCP tools. The initial request omits those individual schemas. Discovery then exposes and invokes an exact selected tool, a later request still stays within the MCP byte budget, and filter/schema changes remove access. Small catalogs preserve ordinary eager behavior. Runtime mode allowlists must include safe local discovery while preserving their restrictions on remote execution.

## Delivery and evidence

Nine PR slices cover the full scope. The delivery record defines focused suites to create with each slice. Use local stdio and loopback HTTP fixtures with synthetic credentials and counters. Test request bodies at the model boundary, actual child cwd/env, pagination, notifications, late replies, cancellation, invalidation during approval and two simultaneous owners. Use latches and observed events instead of short sleeps.

Catalog refresh and deferred selection tests count work on growing catalogs, including malformed/repeated cursors. Resource/prompt fixtures exercise text, structured output, image and binary content, with exact bytes or explicit conversion losses checked at public API, tool and replay boundaries. Verify packed public imports with ambient filesystem, cwd, process and network discovery forbidden during import/construction. A final packed consumer and built-CLI fixture test the whole project-trust, schema-discovery and resource/prompt workflow. Full repository tests, TypeScript build, formatting and Fallow supplement criterion evidence. Checks must leave the candidate clean.

## Decisions to review before implementation

The proposed product defaults are explicit project-definition trust, user-wins whole-entry collisions, a 32 KiB active MCP-schema budget, and user-driven prompt insertion. The API and thresholds must be documented with examples in their owning slice. The scope is the existing agent package and its public MCP boundary. Phase 13 owns forked skills/sub-agent execution, Phase 14 owns package splitting/publication, and Phase 15 owns the real server.
