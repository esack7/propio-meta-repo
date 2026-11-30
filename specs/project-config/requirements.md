# Phase 10 · Project configuration

A collaborator should be able to check out a project, supply their own credentials and run the agent with the same intended project settings. Configuration mistakes should identify the file and field before a model request or MCP process starts.

This implements Phase 10 (`project-config`) of the [maturity roadmap](../maturity-audit-roadmap/design.md#project-config), which depends on the completed permission foundation in Phase 1. Repository selection was explicitly confirmed as **`propio-agent` only**; [repos.txt](repos.txt) is authoritative. The owner subsequently authorized implementing, reviewing, merging, verifying and closing the six planned slices with `bin/factory complete project-config`; see the working agreement in delivery.json.

## Scope

- A shared configuration resolver and Node file-loading facade for user/project settings, with per-field provenance and precise validation.
- Existing user `~/.propio/settings.json`, plus an optional tracked `<workspace>/.propio/settings.json`.
- Operational runtime settings, project permission constraints and configurable skill roots.
- Existing user MCP configuration loaded through the same startup facade, retaining its current file format and credential handling.
- Configuration identity in existing trace snapshots/revision events, and native/sandbox consistency.
- Existing provider configuration, account choice and credential stores remain user-owned; this phase adds no project provider selection or billing fallback.

## Acceptance

| ID | Observable result |
| --- | --- |
| resolution | Explicit defaults, user settings, project settings, environment and CLI/application inputs resolve deterministically into one immutable snapshot with field-level origins. Scalars use CLI/application > environment > project > user > defaults. Missing optional files use documented defaults; arrays and named sections follow the merge rules in design.md. The workspace is fixed when the session starts, not inferred again from tool working directories. |
| validation | Malformed JSON, unreadable present files, wrong types, unknown managed fields, invalid rules/paths and invalid limits fail with logical source file and JSON field path, without echoing private values. Every present file is validated before activation; an override cannot hide malformed settings or drop deny rules. Invalid numeric/boolean environment inputs are explicit errors rather than silent fallback. No provider authentication/network request, MCP child or tool runs after failed operational startup validation. Help, version and offline trace commands remain usable without valid operational configuration. |
| runtime | The agent, tools and context limits consume the shared resolved runtime values. CLI/environment/application precedence and existing explicit constructor options remain compatible. User-only capture/approval controls cannot be enabled by a tracked project file. With no project settings, valid existing user settings and defaults preserve behavior; the old catch-and-ignore settings path is removed. |
| permissions | Project settings may add ask/deny constraints but may not add allow rules, select an approval mode/preset, clear user rules or bypass the user permission ceiling. Deny > ask > allow remains source-independent, including under bypass and pending approval. User/project permissions are reread at turn/approval boundaries; a newly added deny is honored and malformed settings fail closed. Rule sources are visible to the user. |
| user-writes | Always-allow and permission edit commands update only the user-owned store, atomically and with existing lock, cancellation, symlink and private-mode guarantees. Project constraints are read-only and never copied into user settings or silently removed by a user edit command. Unrelated user fields survive writes. Sandbox saves remain unavailable with an actionable host instruction. |
| discovery | Skill roots come from the resolved configuration; declaring-file-relative paths, ordered precedence, duplicates and missing explicit roots have documented deterministic outcomes. Project-configured roots cannot escape the workspace through traversal or symlinks. Without configured roots, the existing project/user defaults and collision behavior remain. Existing user MCP configuration and enable/disable persistence use the shared source context without changing transport/auth behavior or copying credentials into a project file. |
| provenance | Existing configuration snapshots/revision events gain a versioned settings fingerprint and logical per-field sources for the settings actually applied. Equivalent settings, key order and whitespace give the same fingerprint; effective runtime, permission or skill-root changes give a different one. Credentials, raw private MCP/provider files, arbitrary environment values, clock/random IDs and live connection state are excluded from this settings fingerprint and new trace payloads. Secret rotation alone does not change it. Old traces/sessions still load. |
| sandbox | For supported mounted roots, native and sandbox runs apply equivalent runtime settings, skill roots and permission constraints, with host/container paths mapped consistently. The filtered user configuration view copies only permitted non-secret settings and skill content, preserving credential-directory exclusions, host ownership and read-only behavior. An unavailable external configured root fails clearly instead of silently loading a different set or mounting extra host paths. No automatic AWS credential forwarding is reintroduced. |
| reproduction | A credential-free integration fixture using two independent home directories and checkouts demonstrates the same checked-in project behavior with distinct local credential sentinels, correct overrides and secret-free settings provenance. A project change takes effect at the documented lifecycle boundary. README and limits/configuration docs explain schema, precedence, migration, permission sources, sandbox behavior and the Phase 12 MCP boundary. All repository and criterion checks pass at reviewed commits. |

## Boundaries and decisions

Project settings contain `runtime`, `permissions` and `skills` namespaces. User settings retain existing namespaces and opaque unrelated root fields; managed namespaces are validated strictly. Project unknown/unsupported namespaces are errors. Provider/auth data remains in existing private stores. Project `runtime.traceCaptureLevel`, `runtime.allowGlobalInstallsWithoutPrompt`, `permissions.allow` and `permissions.preset` are rejected with guidance to the user-owned configuration or explicit run controls.

Project MCP server definitions, project-server trust/activation, MCP resources/prompts and deferred tool schemas belong to **Phase 12 (`mcp-maturity`)**. Phase 10 unifies loading/provenance of the existing user MCP source; it does not auto-start repository-supplied commands. A project MCP namespace is rejected with an explicit unsupported-field diagnostic rather than ignored or partially activated.

No new provider integrations, credential migration, paid model calls, package publication, live AWS work, package splitting, GUI config editor or general-purpose hot-reload watcher is included. Existing explicit library injection remains supported. Implementation, merging and closing this named spec are authorized through factory complete. Package publication and material scope changes still require their applicable user authorization.

## Open decisions

None blocks this plan. The defaults above follow the roadmap and existing permission/credential boundaries. A later request for trusted project allow rules, project provider/account selection or project MCP activation changes scope and must be planned explicitly.
