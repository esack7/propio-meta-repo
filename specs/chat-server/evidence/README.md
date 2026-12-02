# Phase 15 closeout

Factory completed all seven slices and normal closeout. PRs 2 through 8 merged into propio-server/main, ending at `62b514c745336715288598b126d29529c521fa60`. All eleven acceptance IDs are covered in the [delivery record](../delivery.json). The feature worktree was removed and registered slice branches remain.

[Final CI run 46990586963](https://github.com/esack7/propio-server/actions/runs/46990586963) passed at that exact integrated commit. Its [receipt](final-ci/receipt.json) records Linux Node v22.23.5, the lockfile SHA-256, locked package URLs/integrities and passing checks. The [application log](final-ci/application.log) records 40 passing tests with no skips or failures. CI also checked the production install after pruning development dependencies. The local Node v22.23.3 run supplies development feedback only. The retained CI artifact supplies adoption evidence.

[Verification](verification.json), [remote status](status.json) and [factory closeout](factory-closeout.json) retain integration and final default-branch build proof. The actual application evidence maps agent-core, context, providers, tools, policy, mcp and trace to their public call paths and behavioral checks. Skills and local tools retain their earlier maturity.

## Retained review observations

The reviewers approved the planned slices with the following nonblocking observations still applicable to follow-up work. They are recorded here without claiming additional tests.

- OAuth requests have a 32-pending limit and require cancellation or restart when abandoned. Automatic expiry and Chromium coverage of every /mcp control remain follow-ups.
- Credential storage applies mode 0600 to the main database. Explicit protection of existing directories and SQLite journal files, plus shutdown resilience when a manager close rejects, remain follow-ups.
- Tests restore policy records across restart. A subsequent tool call applying that saved decision remains an additional behavioral check.
- Recovery conservatively supplies an unknown result for a call missing from the context checkpoint. Reconciliation of a separately committed display event with that checkpoint remains a follow-up.
- Closing one session is tested while another awaits approval. Closing it during another session’s in-flight remote call remains an additional isolation scenario. Cancellation cleanup of pending policy entries remains a follow-up.
- The client’s back/forward-cache lifecycle, unknown-session retry handling and removal of the inline-script CSP allowance remain UI follow-ups.
- Usage measurement inputs are persisted incrementally and reduced outside write transactions. The reducer still reads the measurement history on a cache miss, and migration filtering and the old unused usage table remain cleanup opportunities.

Factory resumed the existing web-chat run after its truncated failure feedback omitted two failed tests. Full failure blocks were restored, the blocked delivery status was reconciled after repairs passed, and the resulting candidate received fresh checks, independent review and CI before merge. A concurrent delivery-note edit earlier in the run was restored before resumption. These recoveries preserved the original acceptance criteria and repair budget.

[Factory skill](../../../.claude/skills/factory/SKILL.md) authorized the automated review comments posted on PRs 2 through 8. Their URLs and full rationales remain in delivery.json.
