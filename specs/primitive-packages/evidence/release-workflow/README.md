# Phase 14 release preparation and approval

The owner approved first-publication setup and publication of the exact nine-package2.0.0 bundle prepared from `be61edae23de48601fc865a8d3d3b9090f320f01`. Publication is complete. The successful [Release46910912107](https://github.com/esack7/propio-agent/actions/runs/46910912107) reused all nine matching versions, passed public registry acceptance, promoted default tags and created annotated `v2.0.0` at that source. See the [final public release receipts](../registry-receipt/README.md).

The [original manifest](release-manifest.json) has SHA-256 `1bd509a631ef0fdb22c814fbe95fe1f8e2f0b362fe6ab8624388ea6cb15ebecb`. Its [manual dry-run proof](dry-run-verification.json) identifies run46869998079 and artifact15597412351. All nine tarballs were byte-identical to the [main-build bundle](main-digest-verification.json), and those same bytes were verified again from the public registry after publication. No placeholder versions or replacement artifacts were used.

| Package | Published version |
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

The CLI and reusable packages require Node22 or later. `@propio-ai/providers` remains independently versioned at the locked0.9.0 and was not republished. The private workspace root was not published. Review the [migration guide](https://github.com/esack7/propio-agent/blob/be61edae23de48601fc865a8d3d3b9090f320f01/docs/primitive-packages-migration.md).

The separate publication decision explicitly covered first-publication authentication/provenance and the new names' immediate `latest` exposure. Eight primitives used owner-authenticated npm with hosted provenance from controller `e2c6997a825d26d0a9162f0db5acb80f876f9f3a`, preserving the original artifact source as a separate signed dependency. The CLI used main-workflow trusted publishing. The first CLI upload was accepted but required scanning before availability; its exact version was confirmed before the retained bundle was resumed. Full details and immutable workflow/source identities are in the final receipts.

All nine trusted-publisher configurations were verified for direct publishing and dist-tag management. The temporary isolated npm release session was revoked and its credentials removed. The original expected-main, enablement, ownership, integrity and provenance safeguards remained in effect. These files are historical release evidence, not a request for another publication or authorization to overwrite version2.0.0.
