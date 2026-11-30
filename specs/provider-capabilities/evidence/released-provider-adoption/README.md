# Released provider adoption evidence

Providers0.8.0 was published from4c0ac74e76a1fd07c3bae0db40434f910968aa98 with verified registry gitHead, integrity and release workflow evidence in [provider-release](../provider-release/README.md).

Agent candidate4f078560efeeefed7df558a9e338b30e5fc415fa pins exactly0.8.0 in package.json and npm-shrinkwrap. Its tarball and integrity match the recorded registry artifact. Only the provider package version changes; no unrelated dependency versions or lock entries move. The config loader/resolver/public-factory tests verify the header from a caller-supplied gatewayId, and invalid configuration is rejected before HTTP I/O.

- Full suite:3071 tests and65 snapshots passed; build, formatting and Fallow passed.
- Focused config/prefix/session suites:37 tests passed.
- Packed producer and locked registry package checks each passed build/test against this exact consumer commit. Registry mode installed0.8.0; packed mode0.1.4 is the known unbumped source label.
- Claude approved the source/tests and installed dependency, using runner-supplied package results; see review.json for the file-access limits and non-blocking findings.
- The initial builder sandbox could not resolve npm. The runner completed the normal authorized npm install online; source edits were preserved and the factory continued at round2. No tests were weakened and no new paid model/AWS calls were made.

GitHub CI and owner merge approval remain separate milestones. Bedrock remains deferred, and no agent package publication is authorized by this adoption slice.

## Ready PR handoff

[Agent PR #133](https://github.com/esack7/propio-agent/pull/133) is ready at4f078560efeeefed7df558a9e338b30e5fc415fa. [Claude approval](https://github.com/esack7/propio-agent/pull/133#issuecomment-7265532229) and [post-description CI](https://github.com/esack7/propio-agent/actions/runs/46330748198) match that reviewed commit. The owner decides merging; no agent package publication or AWS validation was performed.
