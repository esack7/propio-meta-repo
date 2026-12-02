# Phase 14 release decision

Status: publication is **not authorized**. Ten implementation slices are verified. `registry-receipt` remains blocked until an authorized public release has passed exact-version acceptance. No public package upload, dist-tag change, or release-tag creation was performed in this run.

Reviewed source: `be3a388792cb7399d95c4dcbf8af4214d4483f7e`, [PR173](https://github.com/esack7/propio-agent/pull/173). Integrated revision: `be61edae23de48601fc865a8d3d3b9090f320f01`. [PR CI](https://github.com/esack7/propio-agent/actions/runs/46867496431) and [main build](https://github.com/esack7/propio-agent/actions/runs/46869249870) passed. The [source review](source-review.json) retains the six local checks and independent approval.

The manual [Release dry run](https://github.com/esack7/propio-agent/actions/runs/46869998079) was dispatched with `mode=dry-run`, `expected_sha=be61edae23de48601fc865a8d3d3b9090f320f01`, and no bundle reuse. It passed. The [retained manifest](release-manifest.json) and [digest verification](dry-run-verification.json) identify all nine candidate tarballs. Each downloaded file matched SHA-256 and SHA-512 integrity, package identity/version, and source revision. Every tarball is byte-identical to the main-build bundle. Both runs used Node 24.10.0, npm 10.9.9 and Linux x64.

Reusable workflow bundle: `workspace-release-be61edae23de48601fc865a8d3d3b9090f320f01`, run `46869998079`, artifact `15597412351`. The manifest SHA-256 is `1bd509a631ef0fdb22c814fbe95fe1f8e2f0b362fe6ab8624388ea6cb15ebecb`. Raw tarballs are retained locally under `specs/primitive-packages/.factory-runs/release-workflow/accepted-dry-run-46869998079` as well as in the workflow archive. No public publication was performed. A future authorized publish uses this exact retained run ID; it must still satisfy the current-main guard and all first-publication prerequisites below.

| Package | Proposed version |
| --- | --- |
| `@propio-ai/policy` | `2.0.0` |
| `@propio-ai/skills` | `2.0.0` |
| `@propio-ai/trace` | `2.0.0` |
| `@propio-ai/context` | `2.0.0` |
| `@propio-ai/tools` | `2.0.0` |
| `@propio-ai/tools-local` | `2.0.0` |
| `@propio-ai/mcp` | `2.0.0` |
| `@propio-ai/agent-core` | `2.0.0` |
| `@propio-ai/agent` | `2.0.0` |

`@propio-ai/providers` remains independently versioned at the locked `0.9.0`; this decision does not publish it or the private workspace root. Node 22 is the workspace minimum. Review the [migration guide](https://github.com/esack7/propio-agent/blob/be61edae23de48601fc865a8d3d3b9090f320f01/docs/primitive-packages-migration.md) and [release/recovery procedure](https://github.com/esack7/propio-agent/blob/be61edae23de48601fc865a8d3d3b9090f320f01/docs/workspace-release.md).

The proposed publication uploads these exact nine tarballs in manifest dependency order under `primitive-staging`, retaining matching immutable versions only when their integrity matches. It repeats ordinary/linked server, browser, NodeNext type and CLI/shrinkwrap acceptance against the exact public versions before explicitly promoting `latest`. The CLI's current `latest` is `1.4.0`; its proposed target is `2.0.0`. Successful publication also creates annotated Git tag `v2.0.0` at the integrated revision.

Eight package names are new. npm assigns `latest` on first publication even with a custom tag, so those names may become publicly installable before post-publication acceptance; restoring tags cannot hide or remove those versions. Existing prior tag targets can be restored. The [npm maintainer report](https://github.com/npm/cli/issues/8490) documents that registry behavior. The release decision must explicitly accept this exposure; dry-run success is not a public registry receipt.

First-publication authentication and provenance remain unresolved external prerequisites. The automated publisher stops before **any** upload while a name is absent. The owner must approve the exact bundle and a first-publication plan that preserves source revision, integrity and provenance, then configure trusted publishers for those names. No placeholders or provenance omission are authorized. Each package's `esack7/propio-agent`, `release.yml` trusted publisher must allow both `npm publish` and `npm dist-tag`; operator confirmation and `NPM_RELEASE_OWNER=esack7` are required. npm 11.21.3 supports these OIDC operations on the pinned Node 24.10.0; artifact verification remains npm 10.9.9. [npm configuration instructions](https://docs.npmjs.com/trusted-publishers/#managing-dist-tags-with-trusted-publishing).

Read-only environment checks found no usable local npm authentication (`npm whoami` returned 401). The only existing repository release variable was `NPM_PUBLISH_ENABLED=true`; owner/trusted-publisher confirmation were unset. These checks changed no account settings, variables or secrets.

After the distinct publication approval and required authentication setup, retain public per-package receipts/provenance and workflow URLs, verify exact public installs, complete `registry-receipt`, and rerun `bin/factory complete primitive-packages` for final integration verification and normal worktree cleanup. The spec remains open until then.
