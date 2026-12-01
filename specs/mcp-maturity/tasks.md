# Delivering Phase 12

[delivery.json](delivery.json) owns statuses, dependencies, PRs and exact-commit evidence. [Requirements](requirements.md) define the criteria and the [design](design.md) defines proposed behavior and risk checks.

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

After implementation is authorized, prepare the worktree and start slices through the bundled workflows. Record independent review, repository gates and criterion-specific checks at their exact commits. Verify every slice and criterion before normal closeout.
