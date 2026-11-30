# Credential-lock reproduction and verification

Baseline: `9d0630ccb77d1e15682443c7b17b62e293e26cb0`.
Corrected signed head: `8842f9f28dfa89da3ac43e509efe5532dbb8671f`.
Ready PR: https://github.com/esack7/propio-agent/pull/141.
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
