# Reproduction and repair design

## Known baseline

The Phase 10 reviewed head and squash merge have the same source tree. Main build run 46509657078 failed twice at the cross-process credential-lock test: the contender resolved `unexpected` instead of rejecting with `AbortError`. The handle-lifetime cause is demonstrated below. Closing the meta-repo spec did not modify the code being tested. Reference-clone dependencies are stale and are not valid reproduction evidence.

## Isolation

Use the bundled preparation and slice helpers for a new worktree. Run Linux tests in Docker with official Node 24.10.0, x86-64 to match CI architecture, an unprivileged container user, and a container-local source copy and dependencies. Record the actual image digest/distribution and emulation. Do not bind host credentials, Docker sockets, home directories or host node_modules into the test container. The initial glibc image is node:24.10.0-bookworm; if its behavior differs from Ubuntu 24.04 CI, investigate the difference explicitly.

Archive only tracked source at an exact commit. Install with npm ci from npm-shrinkwrap.json. Capture isolated storage tests and the full suite, with execution order/worker settings stated. Keep failed baseline evidence. Inspect child ownership, process exit and lock target identity; distinguish a test-isolation bug from a real native-lock failure before choosing a repair.

## Repair boundary

Prefer the smallest change supported by evidence. Keep the real independent-process cancellation and killed-owner recovery checks. Production credential locking must fail closed; retain private path validation and permanent inode ownership. A test-only fix is appropriate only if production locking is shown correct. Linux reproduction tooling/evidence belongs with this spec unless reusable repository tooling is justified by the discovered cause.

## Validation and handoff

One slice, one PR. Both changed-file Fallow and full fallow:check are required. Run build, full tests and format checks at the signed candidate. Validate the corrected source under Linux Docker, including full-suite behavior. A factory mixed-profile review may use the retained Codex gpt-6.1-sol builder and Claude claude-opus-5-5 reviewer; keep the 12-round budget and do not reset it without authorization. Hand back a ready PR after required CI; merging, publishing and close are not authorized for this follow-up.

## Reproduced mechanism

The initial x86-64 Linux isolated storage suite passed (10 tests), but an independent `--expose-gc` probe reproduced exclusion failure while the owning process was still alive before and after contention. Its stderr reported the same FileHandle-GC warning as both GitHub failures. A pending callback that has no externally rooted promise can allow the async continuation/FileHandle to be collected; path-only ownership tracking does not retain the OS handle. Retain the FileHandle strongly for the critical section and release it through the existing explicit cleanup; test forced GC, cancellation and killed-owner recovery without removing the existing assertions.

Colima has two CPUs and 2 GB RAM. The initial emulated x86-64 full suite was killed by the OOM killer (exit 137, memory.events oom_kill=1); that is recorded as a resource failure, not an auth-lock reproduction. The Docker check therefore runs x86-64 focused tests plus an independent forced-GC probe, and runs the full Linux suite on the native ARM64 image to avoid emulation overhead. Both use Node 24.10.0 and exact locked installs. Required GitHub PR CI validates the full x86-64 Ubuntu suite. Do not change shared Colima resources or weaken CI to accommodate the local VM.

The task-owned `evidence/docker-check.sh` archives the exact clean candidate into disposable containers and records source/runtime/resource and before/after results. It never mounts credentials or host node_modules. `--baseline` requires the live-owner GC failure to be observed, rather than accepting any test/setup error as reproduction.

The native ARM64 baseline also reached Node's default heap limit in the 2 GB VM (full exit 134). To run all tests locally within that measured bound, the Docker-only full-suite invocation preserves jest.config.cjs and sets maxWorkers=2 and workerIdleMemoryLimit=256MB. This recycles workers between files; it neither removes tests nor changes assertions, test deadlines or GitHub CI. Record these settings in receipts. The separate forced-GC owner probe remains mandatory and fails the original implementation on both architectures, independent of suite scheduling.

Implementation guidance: retain the actual FileHandle strongly, not merely its numeric descriptor or path, throughout the critical section. A module-owned ownership registry can hold a placeholder during opening and the FileHandle after open, with the existing explicit unlock/close cleanup. Do not fix only the owner fixture or keep a weak/unrooted promise that hides the production lifetime defect. Add a child-process --expose-gc regression proving the owner is still alive, a contender is cancelled without running, and killing the owner releases the lock. Preserve the original non-forced case and private-path tests. Use ownership/GC IPC acknowledgements instead of relying only on longer sleep durations where practical.

## Delivery execution

The helper registered the repair branch before a factory run existed. Factory resume refused adoption because it could not identify a prior attempt; no journal or saved review was synthesized. This authorized focused repair proceeds directly in that registered worktree with recorded checks and a ready PR for independent owner review. No automated Claude approval is claimed.
