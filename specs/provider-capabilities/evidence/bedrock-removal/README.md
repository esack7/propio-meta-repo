# Bedrock removal handoff

The owner requested removing the unused provider rather than waiting for AWS access. The Claude setup session records AWS declining model access; there is no passing Bedrock live result. The unstarted validation slice and its criterion are [retired](../../follow-ups/bedrock-validation-retired.json), not marked passed.

## Reviewed source candidate

- Providers commit: `924d388de8520871b2d05f85139a23633dbacc60`.
- Mixed factory: Codex `gpt-6.1-sol` builder; Claude `claude-opus-5-5` reviewer. The third candidate was approved after fixing evidence-test failures and two review findings (orphaned AWS lock entries and the environment template).
- [PR #24](https://github.com/esack7/propio-providers/pull/24) and [automated reviewer rationale](https://github.com/esack7/propio-providers/pull/24#issuecomment-7266811994).
- [Checks](checks.json): 627 tests / 31 suites; focused removal/config/options/checkpoint/matrix/evidence tests 90 / six suites; build, formatting and Fallow passed. The focused tests are a subset of the full suite. Local check logs are retained beside the report.
- [Review](review.json) is the saved approval, including reviewer limits and non-blocking observations. The reviewer did not rerun checks and could not inspect the external historical evidence directory. The operator revalidated those records and inspected the packed artifact separately.

## Package and historical evidence

[Artifact inspection](artifact-inspection.json) pins the candidate tarball by SHA-256 and confirms no Bedrock dist files/public types/factory type, AWS/Smithy runtime dependency or corresponding lock entries. It is a local source candidate, not a registry release or a consumer compatibility check. The source manifest's 0.1.4 version remains unbumped, following the existing guarded release workflow. Lock comparison removed 79 packages, added none and changed no retained package versions.

[Historical evidence checks](historical-evidence-checks.json) pass the default nine-supported-mode gate, original scoped gate and outcome comparisons against the immutable coverage manifest. Those receipts remain pinned to providers `b266f4056017880271d8213cb2947e686f8cf477` and agent `1504351337c453fb55ef4dd3735e5dd21a37ae5f`. These checks demonstrate readability/integrity of the old records, not live cache behavior of the removal commit. No new paid calls were made.

## Local configuration and remaining delivery

The unused `type: "bedrock"` entry was removed from the owner's private provider configuration after saving a private mode-0600 backup beside it. The nine remaining entries and default `openai-personal` were preserved. No private configuration or credentials are in this evidence directory. AWS account, support and SSO resources were left in place.

The owner decides merging PR #24. A separately authorized Bedrock-free provider release precedes the dependent `bedrock-removal-adoption` agent slice, which will remove agent-specific Bedrock code/docs, adopt the registry artifact, and verify both packed and published packages at the exact commits. That slice is already planned in delivery.json and is blocked by producer merge, not AWS access. Phase 9 remains incomplete until both removal slices are verified. Future Bedrock reintroduction requires separate provider implementation and live acceptance.

## Final PR confirmation

PR #24 is ready at the reviewed commit, with matching GitHub head and description pin. The automated rationale is posted. After the final description edit, [CI run 46339758278](https://github.com/esack7/propio-providers/actions/runs/46339758278) passed clean-install Node 20 and Node 24 tests, Fallow, commit convention and `required`. [Handoff receipt](handoff.json) records the edit timestamp, new run identity and exact head. The PR is open; this is a review handoff, not merge verification.

## Merge verified

PR #24 merged at `ed8304c88311d4b77bd27abae4a586d3de56c7da` with exact reviewed-head proof; [main CI](https://github.com/esack7/propio-providers/actions/runs/46342120491) passed. The factory verified this slice (10/11 total). [Merge receipt](merge.json) preserves the proof. The agent slice is awaiting separately authorized publication of this Bedrock-free provider merge; the [release plan](../bedrock-removal-release/README.md) is ready. Historical ready-PR records above describe the earlier handoff.
