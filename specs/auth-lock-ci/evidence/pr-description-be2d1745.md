The main build's cross-process credential-lock test intermittently allowed its contender to run while the owner process remained alive. The ownership set retained only a path. When a pending operation and its async continuation become unreachable from GC roots, Node can collect the FileHandle and release the OS lock early.

The reproduction uses an unrooted, never-settling operation. A live timer-backed operation retained the handle in the [reviewer's probe](https://github.com/esack7/propio-agent/pull/141#issuecomment-7293536451). The evidence explains the CI fixture failure; it does not establish a normal credential refresh losing its lock.

Retain the FileHandle in the process ownership registry until explicit unlock/close. The independent-process regression forces GC while the owner stays alive, verifies cancellation without running the contender callback, and checks recovery after SIGKILL. Its cancellation timer starts only after an observed real native lock attempt has settled, so slow setup cannot consume the test window. The native wrapper delegates to the actual OS implementation. IPC waits now identify ownership versus GC ticks in their timeout and exit diagnostics.

Validation at `be2d1745ddf21196a517bd5defc59d0d8a23601f`:

- The tightened test still fails with the original lock implementation (`unexpected` during forced GC); all 11 storage tests pass with the fix.
- Original Docker baseline `9d0630c`: Linux x64 and ARM64 forced-GC probes reproduce live-owner exclusion failure with FileHandle-GC warnings matching both failed main builds.
- Docker proof at `8842f9f` (production `lock.ts` is identical at the current head): Node 24.10.0, Debian Bookworm, locked `npm ci`; x64 and ARM64 storage tests and independent GC probes pass; the full ARM64 suite passes all 3,200 tests.
- Native full suite: 186 suites, 3,200 tests, 65 snapshots; build, formatting, `fallow:audit` and `fallow:check` pass. The existing PR matrix validates full Ubuntu x64 coverage on Node 20 and 24.10.0.

The local Colima VM has 2 CPUs and 2 GB RAM. Its initial x64 full-suite attempt exhausted VM memory, and ARM64 exhausted Node's default heap without recycling. The successful full Docker run uses two Jest workers recycled above 256 MB, preserving every test and assertion. x64 is emulated locally. Private-path checks, permanent lock inode behavior, shared VM settings and GitHub CI settings are unchanged.

Receipts and commands are retained in the meta-repo's `specs/auth-lock-ci/evidence/`. The review's pre-existing `config/fileLock.ts` lifetime issue is recorded there for a separate focused follow-up.
