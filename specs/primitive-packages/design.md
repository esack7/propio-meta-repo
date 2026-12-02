# Package layout and migration

## Starting point

The Phase 13 tip of propio-agent is `f7a04e0bb48999164730e2d830ae2106700ea618`. The root package owns the `propio` executable, a shrinkwrap, eleven named subpaths, a wildcard export, development tooling and a manual single-package release workflow. Current packed tests can share the producer's node_modules. The Phase 5 spike also used hoisted dependencies and built the CLI to obtain the session API. These shortcuts would hide a missing dependency in a published package.

The providers reference is `ed8304c88311d4b77bd27abae4a586d3de56c7da`. It already exports a curated ESM root. The agent shrinkwrap resolves providers 0.9.0. Source manifest versions alone are insufficient to identify either release. Use the lockfile, packed integrity and release tags when comparing artifacts.

## Ownership and dependencies

Use a private npm workspace root in propio-agent and public packages under `@propio-ai`. Keep `@propio-ai/agent` as the CLI package to preserve the install command, binary and upgrade path. Providers continues its independent release cycle. The planned package suffixes and allowed relationships follow.

| Package | Owns and may depend on |
| --- | --- |
| providers | Existing provider contracts and adapters in propio-providers. No workspace imports. |
| policy | Capabilities, rules, decisions, approval types and injected owner-scoped stores. |
| skills | Skill metadata, discovery from explicit roots, materialization and precedence. |
| trace | Trace identity, recording, inspection and export. Filesystem operations require an explicit sink, source or path. |
| context | Conversation, memory, summary, prompt planning and serialization. Uses provider message types. |
| tools | Registry, validation, execution contract and portable metadata. Uses policy types. |
| tools-local | Local tools, shell execution and job management. Depends on tools and its declared local implementation dependencies. |
| mcp | Catalogs, remote transports, discovery and typed results. Uses the tools contract. Supply local stdio transport through the CLI/host adapter. |
| agent-core | Agent loop, child execution, session protocol, replay and neutral session-store interfaces. Uses context, tools, policy, trace contracts and provider contracts. |
| agent | CLI composition, interactive and one-shot modes, local stores, credentials, config discovery, rendering, sandbox launcher and distribution assets. Depends on public package entries. |

Move neutral task-list and question contracts to their owning runtime/tools packages. In particular, childBoundary currently imports MCP discovery state and application session tasks. Inject a per-child catalog and selection factory, or move a transport-independent schema selector behind the tools contract. Preserve late revocation, zero-tool scopes and sibling isolation. Resolve any shared diagnostics, JSON protocol or trace types in the owning package before introducing workspace edges. Enforce the graph on type-only and dynamic imports, emitted declarations and runtime imports. A relative path or a TypeScript alias that crosses a package boundary fails the check.

The current MCP SDK 1.29.0 declares cross-spawn as a production dependency. Making the stdio import lazy still installs that dependency. First demonstrate a server-only remote transport and dependency graph using an upstream remote-only package if available, or a split adapter with a remote client implementation and the existing protocol contract tests. Keep process-launching dependencies in the local adapter. Preserve authentication, discovery, capabilities, cancellation and typed results. Exercise stdio from the CLI independently. Inspect the actual production lock and installed graph for terminal/shell packages, and test remote MCP with local execution unavailable.

## Compatibility and build

Inventory the existing root, context, skills, mcp, tools, tools/core, tools/local, policy, agent-core, trace, sessions and auth entries plus documented deep imports. Publish a mapping with named exports and replacements. Keep documented named subpaths as explicit forwarding entries in the CLI package through a migration window. Forward portable sessions contracts to agent-core, retain file-backed session implementations and local OpenAI auth adapters on the application side. Preserve the historic root's CLI behavior and the executable launcher. Keep executable entry points distinct from side-effect-free library imports. Remove the wildcard at the announced major CLI release and document unsupported deep imports with examples. Validate old and new public imports with Node ESM and TypeScript NodeNext, using the published declarations.

Move one package family at a time and keep root test, build, format and audit commands usable at each merge. Build and pack every changed workspace with its production manifest, files, declarations, license and exports. Render dependent versions as registry-resolvable semver ranges before packing. The server fixture uses no workspace links, inherited NODE_PATH, producer node_modules, build tools or pre-existing npm cache. Use an isolated local registry populated with the exact candidate tarballs and locked third-party dependencies, or equivalent isolated tarball resolution. Use a strict installation layout and explicitly declare every directly imported package. Also test ordinary npm installation. Compile consumer types in a separate verification stage so development dependencies cannot conceal a production runtime dependency. Exercise supported Node 20 and 24 CI lanes.

## Integrated evidence

Port the server spike's browser scenario into a disposable consumer fixture owned by propio-agent. Drive a deterministic provider and a remote MCP endpoint. Check actual invocation counts for denial and approval, cross-session answers, event order and history isolation. Run side effects through injected capabilities after construction. For each package test import/construction with application I/O trapped after module loading infrastructure has been accounted for. Cover two independently disposed instances. Carry forward Phase 13 fork/task, crash-recovery and trace regressions through public imports. Track maturity per package with separate columns for boundary checks, install checks and named independent consumers.

## Release and recovery

Use a coordinated version for the newly split workspace packages and CLI, with exact sibling dependencies for the first release. Determine the next compatible major from the actual CLI registry/tag baseline. Keep provider versioning independent and validate the locked provider against the new workspace. Reject unavailable names, mismatched registry ownership, unexpected version collisions, and tarballs that embed local paths before any upload. Generate a dry-run manifest with source SHA, versions, checksums, contents, dependency order and migration notes. Update the existing main-build workflow to archive all candidates. Keep the manual release workflow's expected-main-SHA, trusted publishing, provenance and enablement checks.

Publish verified bytes in dependency order under a staging dist-tag. Record an immutable receipt for each artifact. On retry, reuse an existing version only if integrity matches; stop on conflicts. Run the strict server and CLI fixtures against exact registry versions before promoting default tags. Record prior tag targets and support restoring those tags on promotion failure. The manual release is a distinct operator action. The final receipt slice follows publication and cannot certify a dry run as a registry release.
