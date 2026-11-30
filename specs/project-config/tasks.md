# Phase 10 delivery plan

[delivery.json](delivery.json) owns status, dependencies, PRs and commit-specific acceptance evidence. The rows below describe scope, not copied status. Repository: confirmed `propio-agent` only.

| Order | Slice | Criteria | Deliverable |
| --- | --- | --- | --- |
| 1 | `config-resolver` | resolution, validation | Typed schemas, common source context/resolver, precise non-secret diagnostics and the existing user-only runtime compatibility adapter. Keep CLI project auto-discovery inactive. |
| 2 | `project-permissions` | permissions, user-writes | Explicit-snapshot project ask/deny composition, source-aware descriptions, pending-approval reload and user-only atomic writes. |
| 3 | `config-consumers` | runtime, discovery | Shared runtime limits, configurable ordered skill roots and the existing user MCP loader/persistence bridge. Preserve explicit embedded APIs. |
| 4 | `trace-provenance` | provenance | Versioned canonical applied-settings fingerprint and logical origins in existing trace/revision events, without private file contents or credential-derived identity. |
| 5 | `sandbox-config` | sandbox | Filtered user projection, fixed workspace/path mapping and supported-root parity, with existing broker/permission ownership protections. |
| 6 | `cli-reproduction` | reproduction | Activate one validated startup snapshot/project discovery after all consumers are ready; two-checkout reproduction fixture, offline-command compatibility and user documentation. |

Each slice depends on the previous one. Existing user-only behavior must remain usable between merges; accepting but ignoring project deny rules is not an acceptable intermediate state. The owner has now authorized implementation and worktree preparation through `factory complete project-config`, including eligible merges and normal close.

## Planned verification

| Risk | Evidence planned before implementation |
| --- | --- |
| Silent fallback or ambiguous precedence | Table-driven file/environment/CLI/application resolution tests; malformed or unreadable present files; invalid shadowed fields; precise source/field diagnostics without raw values. |
| Permission elevation or destructive persistence | Cross-source deny/ask/allow cases, bypass/session/pending approval, project changes before answer, corrupt reload, concurrent user writes, symlink target and cancellation; tracked project file bytes unchanged by user save. |
| Skills and MCP divergence | Root ordering/replacement/deduplication, missing/default paths and project traversal/symlinks; existing user MCP formats, filters, toggles and URL-scoped credentials; no project MCP command launch. |
| Trace privacy or misleading identity | Canonicalization, changed applied values, path translation, secret rotation/sentinels, new revision timing and legacy trace/session reads. |
| Sandbox mismatch | Existing filtered-view/broker fixtures plus layered runtime, rule and skill-root parity; excluded credential content, unavailable external roots, read-only saves and no AWS auto-forwarding. |
| Startup regression or unreproducible collaboration | Invalid config blocks provider/MCP/tool effects; help/version/offline trace remain independent; two fresh checkouts/home directories resolve equivalent project behavior with distinct credential sentinels. |

Run the focused suites while implementing, then configured repository checks at the candidate commit. Keep actual results with their commit; no criterion is complete merely because a test name is planned. Use the authorized mixed profile for implementation. Ready PRs use run/resume; the owner has explicitly authorized `bin/factory complete project-config` to merge and close this named spec. Package publication needs separate applicable authorization.
