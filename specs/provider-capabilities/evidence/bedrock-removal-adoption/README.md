# Bedrock-free agent adoption and AWS passthrough correction

Current reviewed agent commit: `da81dd620c3320a2bae282e3357e91f4f68dbda2`. [PR #134](https://github.com/esack7/propio-agent/pull/134) remains the same handoff. The mixed profile uses Codex `gpt-6.1-sol` to build and Claude `claude-opus-5-5` to review.

## PR feedback addressed

The owner [questioned the AWS environment rows](https://github.com/esack7/propio-agent/pull/134#discussion_r4734635912) after Bedrock removal. The automatic wrapper list is for provider credentials and terminal settings; relabelling the inherited AWS entries as generic tools was not a reason to keep them. The final code removes all six AWS credential/profile/region variables from automatic forwarding and deletes the two README rows. Supported-provider keys, terminal/trace settings and the subscription broker remain. Native AWS tools/resources are unchanged, and direct Docker users can pass their own environment variables explicitly. The migration text distinguishes that manual Docker configuration from automatic wrapper behavior.

[Feedback receipt](aws-passthrough-comment.json) records the resolution. The [pre-feedback handoff](before-aws-passthrough-comment/README.md) retains the original reviewed commit and evidence. [Intermediate review](aws-passthrough-intermediate-review.json) approved the code removal and identified the migration sentence that was then clarified before renewed final review.

## Final checks and review

- [Fresh Claude approval](https://github.com/esack7/propio-agent/pull/134#issuecomment-7267970082) covers the whole diff at the current commit. The saved [review](review.json) includes evidence limits and non-blocking notes. The reviewer inspected source and the installed package read-only and did not rerun checks.
- [Checks](checks.json): all seven commands pass. Full tests: 3,070 tests / 176 suites and 65 snapshots. Focused config/guidance/image/prefix/session tests: 70 / five suites; existing sandbox-delegation tests: nine / one suite. Focused tests are subsets of the full suite. Build, formatting, Fallow and Bash syntax pass. Logs are retained beside the report.
- [Initial source CI](https://github.com/esack7/propio-agent/actions/runs/46347309784) passed at the current reviewed commit. Final description-edit CI is recorded in handoff.json after completion.

## Exact package evidence

Providers **0.9.0** was published with owner authorization from `ed8304c88311d4b77bd27abae4a586d3de56c7da`; [registry and published artifact verification](../bedrock-removal-release/README.md) is retained separately.

[Candidate](candidate-package.json) and [published](published-package.json) build/test reports pass against the exact producer and current consumer commits. The source candidate retains its existing 0.1.4 manifest label; registry mode installed actual 0.9.0. [Lock comparison](lock-comparison.json) confirms 79 removed packages, no additions and only the provider version changing. AWS SDK/Smithy/crypto entries are absent; tslib's remaining dev/optional flags are correct.

## Retained history and remaining decision

The original run repaired dummy fixture credentials, stale local providers0.8.0 (with a clean operator npm install), formatting and the first source review findings. The failed test logs, [dependency repair](operator-dependency-repair.json), [first review findings](round-4-review-changes.json) and original handoff are retained. During this follow-up GitHub briefly returned the previous head immediately after a reviewed push. After confirming the new remote and PR heads, the saved publish stage resumed with the same review and round; no edits or test evidence were lost.

Historical Bedrock-labelled journals still cover missing, zero and positive cache counters, retries and totals. Historic live receipts retain their original commits; this deletion does not claim new paid observations. No additional package publication was needed for the wrapper correction.

The owner decides merging PR134. Whole-spec verification and fresh integrated-commit package checks follow merge. Phase9 remains10/11 verified until then. Worktree cleanup and agent package publication remain separate milestones.

## Final ready-PR confirmation

The PR is open and ready. Its GitHub head, description pin and saved Claude approval all match `da81dd620c3320a2bae282e3357e91f4f68dbda2`. [Post-description CI run 46347756806](https://github.com/esack7/propio-agent/actions/runs/46347756806) passed both Node test jobs, Fallow, commit convention and `required`. The [handoff receipt](handoff.json) records the new run identity, edit timestamp and reviewer rationale. This supersedes the original pre-comment handoff and leaves the owner merge decision outstanding.

## Merge and whole-spec verification

PR134 merged at `da6faae6d10f4fae71fb8e9b29836bdd3a5b2ba7`, with exact reviewed-head proof for `da81dd620c3320a2bae282e3357e91f4f68dbda2`; the reviewed and integrated source trees match. [Main build](https://github.com/esack7/propio-agent/actions/runs/46349153704) passed. Fresh [packed-candidate](merged-candidate-package.json) and [published0.9.0](merged-published-package.json) build/test checks both passed at that integrated consumer commit against producer `ed8304c88311d4b77bd27abae4a586d3de56c7da`.

The factory [verified all11/11 slices](merged-verification.json), with no waiting items, issues or acceptance gaps. [Merge receipt](merge.json) retains the source proof and main CI. Historical ready-PR records above describe the prior handoff; this section records its verified merge. Worktrees remain present until close-spec is requested. No AWS live validation is pending; Bedrock reintroduction requires a separate future provider addition.
