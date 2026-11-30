# Reproduction and repair design

## Known baseline

The Phase 10 reviewed head and squash merge have the same source tree. Main build run 46509657078 failed twice at the cross-process credential-lock test: the contender resolved `unexpected` instead of rejecting with `AbortError`. The cause is unconfirmed. Closing the meta-repo spec did not modify the code being tested. Reference-clone dependencies are stale and are not valid reproduction evidence.

## Isolation

Use the bundled preparation and slice helpers for a new worktree. Run Linux tests in Docker with official Node 24.10.0, x86-64 to match CI architecture, an unprivileged container user, and a container-local source copy and dependencies. Record the actual image digest/distribution and emulation. Do not bind host credentials, Docker sockets, home directories or host node_modules into the test container. The initial glibc image is node:24.10.0-bookworm; if its behavior differs from Ubuntu 24.04 CI, investigate the difference explicitly.

Archive only tracked source at an exact commit. Install with npm ci from npm-shrinkwrap.json. Capture isolated storage tests and the full suite, with execution order/worker settings stated. Keep failed baseline evidence. Inspect child ownership, process exit and lock target identity; distinguish a test-isolation bug from a real native-lock failure before choosing a repair.

## Repair boundary

Prefer the smallest change supported by evidence. Keep the real independent-process cancellation and killed-owner recovery checks. Production credential locking must fail closed; retain private path validation and permanent inode ownership. A test-only fix is appropriate only if production locking is shown correct. Linux reproduction tooling/evidence belongs with this spec unless reusable repository tooling is justified by the discovered cause.

## Validation and handoff

One slice, one PR. Both changed-file Fallow and full fallow:check are required. Run build, full tests and format checks at the signed candidate. Validate the corrected source under Linux Docker, including full-suite behavior. A factory mixed-profile review may use the retained Codex gpt-6.1-sol builder and Claude claude-opus-5-5 reviewer; keep the 12-round budget and do not reset it without authorization. Hand back a ready PR after required CI; merging, publishing and close are not authorized for this follow-up.
