# Linux credential-lock CI regression

Fix the repeated main-build failure in `src/auth/openai/__tests__/storage.test.ts` with one focused PR in `propio-agent`.

## Accepted scope

The owner requested a new PR and Docker-based Linux reproduction, and explicitly confirmed the repository list exactly `propio-agent`. Phase 10 (`project-config`) remains closed. Do not merge or publish this follow-up without separate authorization.

## Acceptance

- Reproduce or explain the observed Linux Node 24 failure at agent commit `9d0630ccb77d1e15682443c7b17b62e293e26cb0`, recording container architecture, runtime, source and dependency versions. Compare focused and full-suite execution rather than assuming a timing flake.
- Identify whether the failure is in the test harness, native locking or application code; fix the demonstrated cause with a focused regression. A contender must not run while another process owns the exact lock. Cancellation must leave its callback uncalled; killing the owner must permit recovery.
- Preserve credential-path checks, permanent lock inode semantics, cross-process serialization and existing cancellation behavior. Do not weaken assertions, skip the test, increase timeouts without causal evidence, or globally serialize CI to hide the problem.
- Corrected Linux Docker focused and full-suite checks pass with locked dependencies. Native repository checks and required PR CI pass. Provide a new ready PR with the root cause, before/after evidence and remaining limitations.

No real account credentials, paid provider requests, package publication or unrelated Phase 11 work is needed.
