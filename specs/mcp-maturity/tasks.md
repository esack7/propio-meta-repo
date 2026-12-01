# Delivering Phase 12

[delivery.json](delivery.json) owns statuses, dependencies, PRs and exact-commit evidence. [Requirements](requirements.md) define the criteria and the [design](design.md) defines proposed behavior and risk checks.

## Completion receipt

Factory completed Phase 12 on 2026-12-01 using the mixed Codex/Claude profile. All nine slices and fifteen criteria are verified, with exact reviewed-head and merge evidence for PRs #149–#157. The final integrated commit is `7bb1e612c292b3fea5fe0e73b745beb60e13dc35`. Its [main-build run](https://github.com/esack7/propio-agent/actions/runs/46773151597) passed before normal worktree removal. Branches, specification documents and review history are retained.

The final candidate passed 204 suites, 3,518 tests and 65 snapshots, plus build, formatting, Fallow and the focused workflow check. Required PR CI passed on Node 20 and 24. The workflow exercises compiled and installed CLI wiring, real stdio and a loopback provider, two owners, project activation, live catalogs, deferred selection, resources, media prompts and retained replay. Its clean consumer installation prefers cached packages and can require registry access and a native build toolchain. TTY keyboard and Docker end-to-end behavior were not exercised; sandbox coverage uses the earlier slice fixtures. Reviewer observations remain in the delivery record.

## Slice plan

| Slice | Deliverable | Criteria |
| --- | --- | --- |
| `connection-context` | Make connection execution context explicit. | context, sandbox |
| `content-contract` | Preserve typed MCP content and report projection losses. | content |
| `project-sources` | Resolve project server definitions and source-aware persistence. | sources, persistence |
| `project-activation` | Require explicit trust before activating a project definition. | activation, authority |
| `catalog-updates` | Refresh live server catalogs safely. | catalog, refresh-bounds |
| `resources` | List and read scoped MCP resources. | resources, resource-context |
| `prompts` | Retrieve and explicitly apply server prompt templates. | prompts |
| `deferred-schemas` | Discover and activate tool schemas within a prompt budget. | deferral, selection |
| `consumer-verification` | Verify integrated CLI and packed public-consumer workflows. | workflow |


The first three slices establish explicit connection context, faithful results and inactive project source records. Activate project discovery only with the completed trust path. Live catalogs then underpin resources, prompts and deferred schema exposure. The final slice exercises the combined product through its normal CLI and packed public entry points.

Each focused suite named in the delivery record is an implementation deliverable. Plan its fixture before coding and include help, documentation, schema migration notes and examples in the owning feature slice. Carry the server-spike cwd/environment and fidelity checks into the first two slices. Preserve Phase 7 OAuth isolation, tool filters and no-replay behavior, Phase 9 stable prompt exposure and Phase 10 startup/provenance guarantees.

For consumer verification, carry the integration checks identified by independent review into the combined fixture: successfully select and invoke a deferred tool over a real transport, send a negotiated tool-list notification, and prove a stale or revoked active tool cannot dispatch. Include a prompt with typed media content in the save/replay path. Exercise these through the normal Agent, built CLI and installed public package rather than substituting a manager stub. Document inspection scope and the local discovery tool's permission behavior alongside the schema-budget defaults.

After implementation is authorized, prepare the worktree and start slices through the bundled workflows. Record independent review, repository gates and criterion-specific checks at their exact commits. Verify every slice and criterion before normal closeout.
