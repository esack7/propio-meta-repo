# Providers repair release

The owner authorized publishing the new providers package and continuing with agent adoption.

- Version: `0.8.0`.
- Source commit: `4c0ac74e76a1fd07c3bae0db40434f910968aa98` (the verified PR23 merge).
- [Guarded publish workflow](https://github.com/esack7/propio-providers/actions/runs/46329092081): success.
- [GitHub release](https://github.com/esack7/propio-providers/releases/tag/v0.8.0).
- Registry tarball: `https://registry.npmjs.org/@propio-ai/providers/-/providers-0.8.0.tgz`.
- Registry integrity: `sha512-yIWr83pWCrIqp0kjT2BNmoJR1ruz3ix4Pgxoy9yGlVyZXBjSOe0l+z8mBEJFX3269M8WVzOZQqFjkqpQQ8S6ZQ==`.

The release workflow validated the selected main commit, ran format/build/tests and pack checks, used npm Trusted Publishing, and logged a signed provenance statement. Exact-version npm metadata now resolves the published version with the expected gitHead. The initial latest lookup still showed0.7.0 and an initial exact-version lookup returned404 while the registry propagated; no duplicate publish was dispatched. See `authorization.json`, `workflow.json` and `registry.json`.

The separate `released-provider-adoption` slice updates the agent manifest and shrinkwrap and verifies the locked registry artifact. Bedrock live validation remains deferred, and publication of the agent package is outside the current adoption slice.
