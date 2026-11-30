# Bedrock-free agent adoption

Providers **0.9.0** was published with owner authorization from `ed8304c88311d4b77bd27abae4a586d3de56c7da`. Its registry source, integrity and actual tarball were verified in [the release evidence](../bedrock-removal-release/README.md).

## Reviewed candidate

- Agent commit: `e05684bb0516248575741946670e93e76f52ea5b`.
- [Agent PR #134](https://github.com/esack7/propio-agent/pull/134).
- Mixed factory: Codex `gpt-6.1-sol` builder, Claude `claude-opus-5-5` reviewer.
- [Claude approval and rationale](https://github.com/esack7/propio-agent/pull/134#issuecomment-7267586382); the saved [review](review.json) includes the review limits and non-blocking notes. Claude inspected the source and installed package but did not rerun checks or recompute registry integrity. Operator verification and package checks are recorded separately.
- [Checks](checks.json): 3,070 tests / 176 suites and 65 snapshots; focused config/guidance/image/prefix/session coverage 70 tests / five suites (a subset of the full suite). Build, formatting and Fallow passed. Exact local check logs are retained alongside this report.

## Package compatibility and pruning

Both the [candidate](candidate-package.json) and [published](published-package.json) package build/test checks passed at exact producer `ed8304c88311d4b77bd27abae4a586d3de56c7da` and consumer `e05684bb0516248575741946670e93e76f52ea5b`. The packed source retains its existing 0.1.4 manifest label; registry mode installed actual 0.9.0. These were fresh temporary installs through the bundled verify-packages helper, without editing the source worktrees or publishing.

[Lock comparison](lock-comparison.json) records 79 removed packages, no new packages, and only the provider version changing from 0.8.0 to 0.9.0. AWS SDK/Smithy/crypto entries are absent; tslib's remaining dev/optional classification is correct. The agent manifest, shrinkwrap and installed package match the verified registry artifact.

## Repair history

The first tests caught missing dummy Anthropic credentials in replacement fixtures and the local install still resolving providers 0.8.0. The fixture credentials were corrected. After the builder's offline install could not refresh dependencies, the operator interrupted the runner, waited for the worker to stop and ran locked online `npm ci`. [Dependency repair](operator-dependency-repair.json) confirms providers 0.9.0 installed, the rejection code present, AWS SDK packages absent and tracked source unchanged. The same factory run resumed fresh checks at its saved signed commit, retaining the round counter and earlier failed logs. A formatting issue was then corrected.

[First review findings](round-4-review-changes.json) required removal of an AWS backend label, a Bedrock benchmark example and the stale tslib production classification. All were repaired; fresh checks and both package reports passed at the final commit before Claude approved. The initial failed test logs are retained for audit; they are not current failures.

## Scope and remaining decision

Active Bedrock runtime support, provider-only credential hints and examples are removed. Legacy configuration is rejected by both real agent loaders before fetch, including an unused non-default entry. Other provider behavior and generic AWS tool forwarding remain. Image tests retain MIME/base64 assertions through supported providers. Unchanged Bedrock-labelled historical journal tests still cover missing, zero and positive counters, retries and totals. Historic live evidence stays at its original pins; this source deletion does not claim new live observations.

The owner decides merging PR #134. The factory [delivery verification](delivery-verification.json) confirms 10/11 slices verified, no issues, and only this open PR waiting. Whole-spec verification and integrated-commit package checks follow merge. Worktree cleanup and agent package publication are separate milestones.

## Final ready-PR confirmation

GitHub head, saved Claude approval and the description pin all match `e05684bb0516248575741946670e93e76f52ea5b`. The PR is open and ready, with the automated rationale posted. Following the final description edit, [CI run 46345039471](https://github.com/esack7/propio-agent/actions/runs/46345039471) passed Node20 and Node24.10.0 tests, Fallow, commit convention and `required`. The [handoff receipt](handoff.json) records the edit timestamp, new run identity and exact head.
