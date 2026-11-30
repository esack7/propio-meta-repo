# Bedrock-free providers release

The owner explicitly authorized publication and continued agent adoption. Providers **0.9.0** is published from the verified PR #24 merge `ed8304c88311d4b77bd27abae4a586d3de56c7da`.

- [Guarded release workflow](https://github.com/esack7/propio-providers/actions/runs/46342673942): passed locked install, formatting, build, 627 tests, pack and current-main guards, then npm Trusted Publishing.
- [GitHub release](https://github.com/esack7/propio-providers/releases/tag/v0.9.0).
- [Registry verification](registry.json): version 0.9.0, exact source gitHead, tarball and SHA-512 integrity recorded.
- [Authorization](authorization.json), [prepared inputs and final state](plan.json), [workflow results](workflow.json).

The first exact-version lookup returned 404 while metadata propagated; the next read-only retry succeeded. The failed lookup is retained in registry-initial-lookup.json. No duplicate publication was dispatched.

The next slice is `bedrock-removal-adoption`: pin the agent manifest and shrinkwrap to 0.9.0, remove active Bedrock-only behavior/docs, preserve historical session/trace readability, and verify exact packed/published package compatibility through the mixed factory. Agent package publication is outside this authorization; owner decides merging the resulting agent PR.

The [published-artifact inspection](artifact-inspection.json) verified the actual tarball against the registry SHA-512 integrity and confirmed version0.9.0, no Bedrock dist adapter/export, and no AWS/Smithy runtime dependency. This is separate from the dependent agent candidate/published compatibility checks.
