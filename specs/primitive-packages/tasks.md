# Delivering Phase 14

The [delivery record](delivery.json) owns dependencies, checks, PRs and evidence. Implement each slice in its registered repository. The acceptance IDs are defined in [requirements.md](requirements.md).

| Slice | Deliverable |
| --- | --- |
| provider-contract | Verify public ESM types, explicit configuration, instance isolation and the packed providers artifact. Document the existing version policy and preserve provider API compatibility. |
| workspace-baseline | Introduce the private root and CLI workspace, preserve root CI commands and inventory all existing public subpaths, consumers, dependency edges and release assumptions. Establish a reproducible pack/install harness. |
| leaf-packages | Extract policy, skills, trace and context. Verify individual packed entry points, pure construction and two-owner isolation, including type-level imports. Preserve temporary forwarding exports. |
| tool-packages | Split portable tools from local shell, files and job control. Assert registry behavior, JSON validation and dependency closure using separate portable and local consumer installs. |
| mcp-package | Separate portable remote MCP from process-spawning stdio. Test remote OAuth and capabilities, deferred schemas, cancellation, two owners, local adapter parity and the production install graph. |
| runtime-package | Extract headless runtime and session contracts. Move or inject remaining application, local-tool and transport dependencies. Run protocol, resume, approval, subagent and trace tests through installed entry points. |
| cli-composition | Finish application decomposition, launchers, asset paths and explicit compatibility exports. Remove the wildcard, document the major migration, exercise saved v1–v4 and current sessions, and smoke-test the installed bin and sandbox launcher. |
| consumer-install | Drive the strict clean server browser scenario, CLI install and NodeNext type consumer from exact candidate tarballs. Record installed dependency paths, source SHAs and digests; compare to the spike findings. |
| release-workflow | Adapt main-build and manual release to the workspace. Run a dry publication against a disposable registry including partial failure, matching rerun, digest conflict and tag restoration. Produce a reviewable release manifest. |
| registry-receipt | After the authorized manual release from the integrated release-workflow revision, commit its receipts and migration guide links. Verify exact registry versions with the same clean consumers, compare integrity/provenance and record maturity evidence per package. Leave this slice pending while release authority or registry evidence is outstanding. |

The first slice in each repository adds the root npm script named in factory_checks. It accepts a slice ID and criterion ID, runs the corresponding assertions, and fails on unknown combinations or missing fixtures. Each subsequent slice adds its own scenarios before review. Run the repository checks as well. Each proof records the reviewed commit and the actual artifacts it exercised.

The providers root already has explicit exports. Use the existing provider package version where the contract passes. Test a packed candidate independently if provider changes affect consumers. The workspace requires one tarball per publishable package, so the multi-package consumer harness must stage the full graph. A successful root-only pack or a workspace install cannot certify that graph.

After release-workflow merges, use its preview to identify exact versions, commit, integrity, and expected tag changes for the release decision. If the manual publish is pending, keep registry-receipt open with the release action recorded. Complete normal factory verification and cleanup after registry evidence is recorded.
