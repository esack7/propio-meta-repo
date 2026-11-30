# Design: project configuration

## Baseline and ownership

Planning uses refreshed `propio-agent` main `da6faae6d10f4fae71fb8e9b29836bdd3a5b2ba7`. No provider-library or server changes are needed.

| Current area | Evidence and gap |
| --- | --- |
| Runtime | `src/config/runtimeConfig.ts` resolves CLI > environment > user settings > defaults, but its settings reader catches all errors and returns an empty object. Most values are cast without a common schema. |
| Permissions | `src/config/permissionStore.ts` separately reads settings, validates permission rules, preserves unrelated keys and safely writes through user-owned links/locks. `src/policy/` is filesystem-independent. Preserve these guarantees. |
| MCP | `src/mcp/config.ts` separately reads `~/.propio/mcp.json` (or its sandbox view), with an existing validator and persistence API. Startup loads it independently in `src/index.ts`. |
| Skills | `src/skills/loader.ts` hard-codes project `.propio/skills` then user `~/.propio/skills`; `nodeLoader.ts` already accepts explicit ordered roots. |
| Trace | `src/agent.ts` already emits configuration revision identities and a redacted overall fingerprint. That includes operational state; it is not a portable identity of layered settings. |
| Sandbox | `src/auth/openai/sandboxHost.ts` creates a filtered user config view. Settings currently copy permissions and capture level; project files are in the mounted workspace. Existing host-path mapping and credential exclusions must survive. |

Keep resolution/schema logic separate from Node filesystem access. CLI adapters own file discovery, settings writes and sandbox paths; `policy`, reusable skill APIs and MCP protocol code receive explicit data/capabilities rather than importing an ambient home-directory loader.

## Sources and schema

The stable session workspace is the workspace the caller supplies, or the startup working directory under current CLI semantics. Read only `<workspace>/.propio/settings.json`; do not walk parents, guess a Git root or change the source when a tool runs elsewhere. Keep user settings path resolution consistent with the existing host/sandbox configuration view. Explicit application contexts can supply paths/data for tests and embedded use.

Use a typed resolved snapshot with effective runtime values, user/project permission contributions, ordered skill-root descriptors, the existing user MCP configuration, logical source identities and a separate safe settings projection. Treat snapshots as immutable and scoped to their caller/session context; do not cache one workspace or home globally for other Agent instances. Parse/validate all selected files before activating the snapshot. Missing optional files are empty; present unreadable, dangling-link, non-object or malformed files are errors. Reuse existing rule/MCP validation without leaking raw values in error text.

User settings keep unrelated root fields for backward-compatible updates; validate owned namespaces strictly. Project settings accept only `runtime`, `permissions` and `skills`. A schema/version domain belongs in the resolver and fingerprint; do not require adding a version property to existing settings files. Existing `~/.propio/providers.json`, `mcp.json` and OAuth stores are not migrated or consolidated on disk. The startup facade can compose those existing readers while exposing one source context to consumers.

### Resolution rules

| Section | Rule |
| --- | --- |
| Runtime scalars | Explicit CLI/application override > supported environment variable > project value > user value > code default. No coercion of JSON strings to numbers/booleans. Environment text is parsed strictly. Existing application-supplied runtime configs remain explicit inputs, not silently replaced by filesystem discovery. |
| Validation | Validate every selected file before merging. Invalid shadowed file fields are errors too. A present invalid environment override is an error, not fallback. File errors name a source and JSON path; environment errors name the variable; never include a private value. |
| Runtime ranges | Declare a complete field schema using current operational semantics: finite integers for counts, positive iterations and timeouts, nonnegative retry counts where zero disables retries, actual booleans, and valid capture enum. Enforce default Bash timeout <= maximum. Preserve other documented zero-sentinel behavior and document each constraint; do not invent arbitrary upper caps. |
| User-only controls | Project capture-level or global-install-without-prompt fields are rejected. Project permissions cannot set `preset`/`allow` or a mode. Existing explicit user/CLI controls continue to work within deny/ask constraints. |
| Permission rules | Keep user rules and add project ask/deny lists; deduplicate identical rules without losing contributor origins. Project empty arrays do not erase user rules. Every deny beats every ask, which beats allow/session grants. |
| Skills | `skills.roots` is an ordered string array for that scope; omission preserves its existing default root, while an explicit empty array disables that scope's filesystem discovery. A scope's configured list replaces that scope's default, not the other scope. Keep current project-then-user root precedence and scoped collision diagnostics. Resolve relative paths against the logical settings-file directory (also when the file is a symlink; the physical target is used for read/write safety, not as a new relative-path base), `~` only against the explicit user-home context, and deduplicate canonical roots deterministically. |
| Root boundaries | Newly configured project roots must resolve inside the fixed workspace, including symlink targets; invalid or missing explicit roots identify their source field. Missing default roots still mean no skills. User-owned roots may be external in native mode; sandbox availability is checked separately. Preserve existing explicit `loadSkills` API and absent-config discovery compatibility. |
| MCP | Route the existing user file and persistence path through the shared context; preserve whole server definitions, filters, URL-scoped OAuth identities and private environment values. This phase introduces no same-name project/server secret merge because project servers are Phase 12. |

For example, a project can track:

```json
{
  "runtime": { "maxIterations": 30, "bashDefaultTimeoutMs": 60000 },
  "permissions": { "ask": ["bash(git commit:*)"], "deny": ["bash(git push:*)"] },
  "skills": { "roots": ["skills"] }
}
```

The skill root above is `.propio/skills` because it is relative to `.propio/settings.json`. Credentials stay in the collaborator's user configuration. A CLI `--max-iterations` value wins over the project default, while a user deny still wins over any approval mode or grant.

## Permission integration and writes

Use a CLI-owned composition adapter around the existing user permission store. Do not put Node IO in the policy primitive. Loading returns the effective user/project constraints with origins. Updating applies the change to user-owned settings only, then returns the effective merged view. A command targeting a project-owned constraint must report its read-only source; never pretend it removed that constraint by changing the user file.

Keep cross-process locks, cancellation checks, private file modes and user settings symlink handling. Saving an always-allow must not copy project rules into the user file or modify tracked project settings. Re-read project and user permissions when a turn begins and when a pending approval is answered; a deny added while waiting must win. Malformed reloaded settings stop the operation rather than retaining an undocumented permissive fallback. Test existing concurrent-write and approval races alongside project-source cases.

## Lifecycle and safe rollout

Initially wire the existing user-only runtime compatibility adapter to the shared resolver so the new module is used in production without prematurely activating project settings. Subsequent slices integrate permission, runtime, skill and MCP consumers using explicit snapshots. **Do not enable automatic CLI project-file discovery until every consumer can validate and enforce the same snapshot.** Avoid an intermediate release that accepts project deny rules but ignores them.

The final integration resolves one startup context before provider credential refresh, model IO, MCP process/connection startup or tool execution. Help, version and offline trace dispatch remain before operational config loading. Existing explicit Agent/library configuration and in-memory policy/skill injection remain usable without forced local files.

Runtime limits, MCP source and skill-root selection are startup-scoped unless an existing explicit runtime/menu API changes them. Such file changes require restart and documentation says so. Permission rules keep their existing next-turn/pending-approval reload semantics. On a permission refresh, combine the newly applied permission contribution with the other settings actually in use; do not claim unapplied runtime file changes took effect. There is no filesystem watcher or general live MCP/skill reconnection feature in this phase.

## Trace provenance

Add a versioned `settingsFingerprint` and safe logical per-field sources to the existing configuration snapshot/revision flow; preserve the current overall fingerprint and opaque revision ID meanings. Hash a canonical projection of applied runtime, permission and skill-root settings with deterministic key order, normalized logical workspace/home-relative paths, explicit defaults and a domain such as `propio-settings/v1`. Equivalent formatting/order is identical; an applied setting change differs.

The settings fingerprint is specifically an identity of managed Phase 10 settings, **not a digest of raw private files or every connection argument**. Exclude provider credentials, OAuth tokens, raw `mcp.json`/`providers.json`, MCP environment/arguments/credential-bearing URLs, unknown opaque user fields, arbitrary process environment, timestamps, random revision IDs and connection/tool counts. Existing redacted MCP/provider metadata remains separate. Do not serialize permission command text or arbitrary filesystem paths as new trace payload fields merely to explain the fingerprint. Origins can name scope, logical file and JSON pointer; no source file contents.

A credential rotation must not change this settings fingerprint. Changes actually applied through existing runtime APIs or permission reloads must revise it before their affected operations. Old journals lacking the fields remain readable. Fixtures compare whitespace/key-order changes, secret sentinels, meaningful setting changes and native/container path translations.

## Sandbox behavior

Use the fixed host workspace identity and existing path mapper. The project settings file stays in the workspace mount. Extend the filtered user view only for validated non-secret settings needed by these consumers; do not copy provider/auth stores, arbitrary settings fields or secret-bearing directories. Preserve the subscription broker and the private-settings symlink protections. File errors surface before model/MCP use.

Support root mappings already available through the workspace and filtered user configuration view. A native-only external skill root that is unavailable in the sandbox must fail with a clear source/path diagnostic, not be silently dropped or cause a new host mount. Do not broaden automatic environment forwarding or bring back AWS provider variables. Native and sandbox tests must cover user deny + project constraints, runtime override order, supported skill roots, read-only saves and excluded credential content. Use stubbed Docker/process fixtures; a paid provider or live Docker account is not required.

## Delivery and evidence

Six sequential PR slices are recorded in [delivery.json](delivery.json). Each has behavioral criterion checks plus repository checks (tests, build, format and Fallow). New test paths identify suites to create during implementation, not tests claimed to exist today. No package producer changes or publication are required; use the agent's existing exact provider dependency normally.

The last slice activates project discovery and supplies a two-checkout/two-home reproduction fixture with local credential sentinels and no live model calls. Pin final evidence to the reviewed agent commit and dependency lock. Store sanitized results in this meta-repo spec when implementation is authorized. Completion requires every criterion and slice verified; PR readiness, merge verification and worktree cleanup remain separate milestones.

### Builder handoff guidance

Format modified TypeScript/Markdown with the installed repository formatter before returning `built`; this is source preparation, while the runner still owns the recorded full checks and commits. When repairing an exported/inferred type boundary, check declaration emission (`npm run build`, not only `--noEmit`) together with Fallow so fixing one gate does not recreate the other failure. Prefer concrete consumed types or explicit public return annotations; do not add fake type usages or suppressions. This guidance does not change scope or increase the configured build-round budget.

### Integration checks carried forward from resolver review

- The permission integration must sanitize errors on reload and writes as well as startup; the legacy FilePermissionStore currently includes rule/preset text in some errors.
- Final CLI activation must validate settings before first-run interactive OpenAI setup, not merely before normal provider initialization.
- Treat a dangling symbolic link at the parent `.propio` directory as an unreadable selected source, not an absent optional settings file.
- Provenance must account for permission-preset origins and explicitly empty skill-root lists, not only scalar runtime fields and nonempty rule lists.
- As consumers are integrated, keep snapshot types readonly as well as the existing recursive runtime freeze, without reintroducing unconsumed exported types.

These checks clarify existing validation, provenance and activation criteria; they add no new integration, publication or paid-test scope.

Further resolver-review carry-forward for the integration slices: escape control characters in unknown field names before project auto-discovery; validate internally conflicting environment timeout pairs even when higher layers override them; document strict empty-environment and timeout-ordering migration behavior; and cover startup diagnostics for bad runtime/environment input and unreadable sources. Update the old README claim that only invalid effective capture values fail. These are refinements of the existing strict-validation and reproduction criteria.
