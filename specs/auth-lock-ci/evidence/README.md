# Credential-lock reproduction and verification

Baseline: `9d0630ccb77d1e15682443c7b17b62e293e26cb0`.
Initial corrected signed head: `8842f9f28dfa89da3ac43e509efe5532dbb8671f`.
Current head after review nits: `be2d1745ddf21196a517bd5defc59d0d8a23601f`.
Merged PR: https://github.com/esack7/propio-agent/pull/141.
Integrated commit: `59158395ce79725d49fa55e5c3fc9b238c95087f`; the current worktree remains retained.
Both inputs use the same npm-shrinkwrap SHA-256 `07124a626b77c942369d378a67d7558407b3fc1da86d9a61ff3e97e5856d2235`, including `os-lock@2.0.0`.

The path-only ownership set did not strongly retain the open FileHandle while an operation was pending. Explicit garbage collection closed its descriptor and released the kernel lock with the owner process still alive. Both failed GitHub main builds had the same FileHandle-GC warning. The repair keeps the FileHandle in the module's ownership registry until explicit unlock/close.

| Check | Baseline | Corrected head |
| --- | --- | --- |
| Linux x64 independent forced-GC probe | Live owner; contender ran; GC warning | Live owner; contender cancelled; callback not run; killed-owner recovery passed |
| Linux ARM64 independent forced-GC probe | Same exclusion failure | Exclusion, cancellation and killed-owner recovery passed |
| Linux x64 / ARM64 storage suite | 10 passed (no forced-GC regression yet) | 11 passed on each architecture |
| New forced-GC Jest regression with baseline lock.ts | 1 failed, 10 passed | 11 passed |
| Full native macOS suite (Node 22.23.3) | Not rerun | 186 suites / 3,200 tests / 65 snapshots passed |
| Full Linux ARM64 suite (Node 24.10.0) | Default Node heap exhausted | 186 suites / 3,200 tests / 65 snapshots passed with worker recycling |

See `docker-baseline-9d0630cc.json`, `docker-candidate-8842f9f2.json`, architecture-specific directories, and `native-checks.json`. Container-state receipts include actual image identities; runtime receipts record the commit, Node, kernel, architecture, OS, UID, memory and dependency-lock hash. `linux-baseline-emulated` retains the initial x64 full-suite attempt (exit 137, OOM killer), not a lock reproduction. ARM64 baseline exit 134 was Node heap exhaustion. Neither is counted as evidence that the auth test failed.

## Commands

From `specs/auth-lock-ci/repos/propio-agent`, the baseline command was run while HEAD was the baseline; the candidate command was run at the corrected signed head. The script requires clean tracked source and archives HEAD, so **do not run `--baseline` on the fixed head expecting the old failure**. Reuse the retained receipts to compare those historical inputs without changing the registered branch.

```sh
bash ../../evidence/docker-check.sh --baseline # historical baseline HEAD
bash ../../evidence/docker-check.sh            # corrected clean HEAD
npm test -- --runInBand --runTestsByPath src/auth/openai/__tests__/storage.test.ts
npm test -- --maxWorkers=2
npm run build
npm run format:check
npm run fallow:audit
npm run fallow:check
npm run test:outcomes:runner
npm run test:outcomes:safety
npm run test:outcomes:report
```

Docker uses official `node:24.10.0-bookworm` (Debian 12), fresh `npm ci` from the exact shrinkwrap, and an unprivileged user with only a read-only tracked-source input. x64 uses emulation. The shared Colima VM has two CPUs and 2 GB RAM. x64 runs focused tests and the separate GC probe. ARM64 runs those plus the full suite with `maxWorkers=2` and `workerIdleMemoryLimit=256MB`, preserving all other Jest settings and assertions. The driver removes only the containers it created. No host credentials, host node_modules, Docker socket, global VM changes or CI changes are involved. Full Ubuntu x64 coverage is supplied by the PR's existing Node 20 / 24.10.0 matrix.

The ready PR is for independent owner review. No automated factory approval is claimed: the registered repair started before a factory run existed, and resume refused adoption rather than inventing prior attempt history. Phase 10 remains closed; this follow-up remains open pending the owner's merge decision.

## GitHub handoff

PR #141 is OPEN and ready for review at the corrected signed head. [CI run 46522312272](https://github.com/esack7/propio-agent/actions/runs/46522312272), attempt 1, passed all required checks on Ubuntu x64: Node 20, Node 24.10.0, Fallow, commit convention and the required aggregate. `pr-141.json` confirms the exact head; `pr-ci-46522312272.json` records every job and step. No merge has been performed.

## Review nits at be2d1745

[Review feedback](review-feedback.md) reports no blockers at 8842f9f. The owner requested fixing the nits immediately. The signed follow-up changes only the regression test: a native-delegating observer starts cancellation after an actual lock attempt settles, asserts an attempt occurred, and gives IPC waits context-specific messages. The PR description now limits exposure claims to the demonstrated unrooted operation. Production lock.ts is identical to the reviewed fix.

`nits-regression-before.log` demonstrates the updated test still fails with the original lock.ts. `nits-native-checks.json` and logs record 186 suites / 3,200 tests / 65 snapshots, build, format, changed-file audit pinned to origin/main, and full Fallow passing. `docker-candidate-be2d1745.json` renews both Linux architectures at this exact head: 11 storage tests and independent exclusion/cancellation/killed-owner recovery probes pass on each, and the full ARM64 Linux suite passes all 3,200 tests with the same documented worker recycling. Earlier receipts remain historical evidence.

Editing the PR description triggered run 46526481369 on the old 8842f9f head. It was cancelled before pushing the new head to conserve Actions minutes; `nits-superseded-ci.json` records the specific run and final cancellation. Run 46526597824 is the new-head CI validation. The separate pre-existing config/fileLock.ts finding is recorded in review-feedback.md and is outside this PR.

[CI run 46526597824](https://github.com/esack7/propio-agent/actions/runs/46526597824), attempt 1, passes all required checks at be2d1745: Node 20, Node 24.10.0, Fallow, commit convention and required aggregate. `pr-141-be2d1745.json` confirms the ready PR, exact head and clarified description; `pr-ci-46526597824.json` records successful jobs and steps. Owner review and merge remain pending.

## Merged verification

PR #141 merged on 2026-11-30 at `59158395ce79725d49fa55e5c3fc9b238c95087f` with exact reviewed head `be2d1745ddf21196a517bd5defc59d0d8a23601f`. The reviewed and integrated source trees are identical (`merged-source.json`). The refresh helper fast-forwarded the clean reference clone to this merge.

[Main build 46529193862](https://github.com/esack7/propio-agent/actions/runs/46529193862), attempt 1, passed at the integrated commit: all 186 suites / 3,200 tests / 65 snapshots, formatting, declaration build, Fallow, package-candidate build and artifact upload. `main-build-46529193862.json` records jobs and steps; `main-build-test-summary.log` preserves the test summary and storage-suite pass. This verifies the previously failing default-branch pipeline on the merged source.

Factory verification records the exact squash merge and all three acceptance criteria as verified. The spec worktree and local branch remain retained; closing and the separate config/fileLock.ts follow-up have not been requested. No release was performed. Earlier handoff sections describe historical review states.
