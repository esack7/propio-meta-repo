The main build intermittently allowed a credential operation to run while another live process held its account lock. The ownership set retained only a path, so garbage collection could close an otherwise unreachable FileHandle and release the OS lock before the operation finished.

Retain the FileHandle in the process ownership registry until explicit unlock/close. Extend the existing independent-process test with forced GC, preserving cancellation without callback execution, live-owner checks, and recovery after SIGKILL. Private-path checks, permanent lock inode behavior, and CI scheduling are unchanged.

Validation at `8842f9f28dfa89da3ac43e509efe5532dbb8671f`:

- Regression fails before the fix (contender resolves `unexpected` during forced GC); all 11 storage tests pass after it.
- Docker baseline at `9d0630ccb77d1e15682443c7b17b62e293e26cb0`: independent forced-GC probes reproduce the exclusion failure on Linux x64 and ARM64, with the owner alive and FileHandle-GC warnings matching both failed main builds.
- Corrected Docker source: Node 24.10.0, Debian Bookworm, locked `npm ci`; x64 focused tests and the independent GC probe pass; ARM64 focused tests, GC probe, and all 3,200 tests pass.
- Native full suite: 186 suites, 3,200 tests, 65 snapshots; build, formatting, `fallow:audit`, `fallow:check`, and outcome runner/safety/report checks pass.

Docker resource limit: the local Colima VM has 2 CPUs and 2 GB RAM. The original x64 full-suite attempt exhausted VM memory; native ARM64 also exhausted Node’s default heap without worker recycling. The corrected full Docker run uses two Jest workers recycled above 256 MB, with all tests and assertions retained. x64 runs under emulation locally; the existing PR matrix supplies full Ubuntu x64 coverage on Node 20 and 24.10.0. No shared VM or GitHub CI settings changed.

Reproduction receipts and commands are retained in the meta-repo’s `specs/auth-lock-ci/evidence/`. No package release is included.
