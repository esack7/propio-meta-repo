# Phase 14 public release receipts

All nine approved packages are published. The successful [final Release workflow](https://github.com/esack7/propio-agent/actions/runs/46910912107) completed public-registry acceptance, default-tag promotion and annotated `v2.0.0` creation at `be61edae23de48601fc865a8d3d3b9090f320f01`. [Receipt PR174](https://github.com/esack7/propio-agent/pull/174) merged as `6fdee8bee61039a46ae30d0919e90b6f81cad22f`. All11 slices and acceptance criteria verified, post-merge builds passed for both repositories, and factory completed normal closeout. Both feature worktrees were removed; registered branches and spec documents remain. See [closeout proof](closeout.json) and [final verification](final-delivery-verification.json).

| Package | Published version |
| --- | --- |
| [@propio-ai/policy](https://www.npmjs.com/package/@propio-ai/policy/v/2.0.0) | 2.0.0 |
| [@propio-ai/skills](https://www.npmjs.com/package/@propio-ai/skills/v/2.0.0) | 2.0.0 |
| [@propio-ai/trace](https://www.npmjs.com/package/@propio-ai/trace/v/2.0.0) | 2.0.0 |
| [@propio-ai/context](https://www.npmjs.com/package/@propio-ai/context/v/2.0.0) | 2.0.0 |
| [@propio-ai/tools](https://www.npmjs.com/package/@propio-ai/tools/v/2.0.0) | 2.0.0 |
| [@propio-ai/tools-local](https://www.npmjs.com/package/@propio-ai/tools-local/v/2.0.0) | 2.0.0 |
| [@propio-ai/mcp](https://www.npmjs.com/package/@propio-ai/mcp/v/2.0.0) | 2.0.0 |
| [@propio-ai/agent-core](https://www.npmjs.com/package/@propio-ai/agent-core/v/2.0.0) | 2.0.0 |
| [@propio-ai/agent](https://www.npmjs.com/package/@propio-ai/agent/v/2.0.0) | 2.0.0 |

The [final publisher receipt](registry-receipt.json) is `tagged` and confirms that all nine versions were reused with matching integrity in the recovery run. The [workflow metadata](release-workflow.json), [annotated tag object](git-tag-object.json) and [observed final tags](final-tags.json) retain the actual results. The original [approved manifest](../release-workflow/release-manifest.json) and all tarballs remained unchanged; its SHA-256 is `1bd509a631ef0fdb22c814fbe95fe1f8e2f0b362fe6ab8624388ea6cb15ebecb`.

[Public artifact verification](public-artifact-verification.json) records all nine downloaded registry tarballs matching SHA-256/SHA-512 and their actual public Sigstore attestations passing certificate-chain, issuer, workflow identity, controller revision, subject digest and original-source checks. Per-package `*-publication.json` and `*-public-attestations.json` files retain the registry metadata and attestations. The CLI shrinkwrap's eight sibling URLs/integrities also [match the public registry](public-sibling-shrinkwrap-check.json).

The eight new primitives were published through owner-authenticated npm 11.21.3 with hosted provenance from [bootstrap workflow46902825465](https://github.com/esack7/propio-agent/actions/runs/46902825465). Its controller was `e2c6997a825d26d0a9162f0db5acb80f876f9f3a`; the original artifact source `be61edae23de48601fc865a8d3d3b9090f320f01` is a separate signed resolved dependency. The controller verified the retained exact bytes and did not rebuild package code. No placeholder version was published.

The CLI was accepted through OIDC in [Release46909369517](https://github.com/esack7/propio-agent/actions/runs/46909369517), with source/controller `be61edae23de48601fc865a8d3d3b9090f320f01`. That run failed its immediate availability assertion while npm scanned the accepted upload. The version was confirmed read-only before the same bundle was resumed in successful run46910912107. No duplicate CLI upload occurred. Preserve both the original publication provenance and successful final acceptance/promotion workflow. The receipt branch adds bounded processing waits, accepted-upload persistence and regressions for this observed behavior. [npm processing guidance](https://github.blog/changelog/2026-07-28-npm-publish-time-malware-scanning-and-dual-use-metadata/).

All nine package trusted publishers were configured for `esack7/propio-agent`, `release.yml`, with direct publishing and dist-tag access. Authoritative configurations are retained in `*-trusted-publisher.json`. Repository owner/confirmation variables were set only after verification. The temporary isolated npm session was [revoked and its local credentials removed](auth-cleanup.json); the global user npm configuration was unchanged.

`@propio-ai/providers` remains independently versioned at the locked 0.9.0 and was not republished. Node 22 is the new workspace minimum. See the [migration guide](https://github.com/esack7/propio-agent/blob/be61edae23de48601fc865a8d3d3b9090f320f01/docs/primitive-packages-migration.md). Registry fixtures establish installation and behavior; independent production adoption remains tracked per primitive for Phase 15 and later consumers.

## Per-package maturity evidence

Boundary evidence is retained in [consumer acceptance](../consumer-install-37eb62d/verification.json) and the verified slice records in [delivery.json](../../delivery.json). Public install/provenance evidence is retained above. A named fixture is synthetic acceptance, not an independent production application.

| Package | Boundary checks | Public install checks | Named consumers exercised | Independent production adoption |
| --- | --- | --- | --- | --- |
| policy | passed | passed | CLI; clean server/browser fixture | outside-CLI adoption pending |
| skills | passed | passed | CLI; skills contract and invocation fixtures | second production consumer pending |
| trace | passed | passed | CLI; clean server/browser fixture | outside-CLI adoption pending |
| context | passed | passed | CLI; clean server/browser fixture | outside-CLI adoption pending |
| tools | passed | passed | CLI; clean server/browser fixture | outside-CLI adoption pending |
| tools-local | passed | passed | CLI; local shell/file contract fixture | second production consumer pending |
| mcp | passed | passed | CLI; remote MCP server/browser fixture | outside-CLI adoption pending |
| agent-core | passed | passed | CLI; clean server/browser fixture | outside-CLI adoption pending |
| agent | explicit compatibility exports passed | installed CLI and pinned closure passed | version/help, saved-session, sandbox and CLI fixtures | application package; no claim of primitive level 4 adoption |
