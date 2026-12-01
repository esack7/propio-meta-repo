# Phase 11 · Tools hardening

An operator can run independent reads together, retrieve web content, track tasks, answer a question, leave a shell command running across turns, and undo the file changes captured during a turn. The implementation repository is `propio-agent`. The prerequisites are Phase 1 permissions and Phase 3 tool-call rendering. [Roadmap brief](../maturity-audit-roadmap/design.md#tools-hardening)

## Acceptance criteria

- **boundary** — A packed MCP-only consumer imports and constructs the registry without loading local shell, filesystem implementations, application code or process state. A separate local entry point accepts explicit dependencies. The existing public tools consumer still builds and runs.
- **configuration** — Production tool modules accept explicit workspace and focused options and have no RuntimeConfig imports or process.cwd() fallbacks. Two tool sets in one process use independent roots and limits. CLI and sandbox defaults resolve through existing configuration.
- **scheduling** — Two independent authorized reads overlap, the active count stays within the bound, and writes and unknown-effect calls execute exclusively in request order. Invalid or denied calls never reach implementations. The next model request contains exactly one result per call in request order.
- **interruption** — A fixture interrupts a mixed batch with completed, active and queued calls. Completed results survive resume, queued effects never start, and uncertain calls never replay automatically. Numbered live and replayed events identify the same calls and terminal outcomes.
- **fetch** — A permitted GET returns bounded external content. Denial prevents any request, redirect authorization covers the new destination, and unsupported URLs, excess size, timeout and cancellation return structured outcomes. A fixture confirms no ambient credentials are forwarded.
- **tasks** — The normal tool registry exposes task creation, listing and status updates. IDs stay stable across save/resume, unknown IDs and invalid statuses leave the list intact, legacy snapshots load, and two concurrent sessions cannot read or change each other’s tasks.
- **questions** — An interactive CLI and a headless protocol consumer answer a tool question by ID. A wrong-session, stale or duplicate answer cannot resolve a question or grant permission. Interrupt, replay, close and noninteractive operation without an answer channel leave no blocked turn.
- **jobs** — An authorized background command returns a job ID while a child is running. Status, bounded output, exit, timeout and stop are observable across turns. Denial prevents launch, other sessions cannot access jobs, and a stale ID cannot signal an unrelated process.
- **cleanup** — Process-group tests observe descendants exit after stop, timeout, interrupted launch and orderly session shutdown. A second session’s job continues running. Existing foreground bash, interrupt and operator shell cleanup continue to work.
- **rewind** — The built CLI previews created, modified and deleted paths, cancellation changes nothing, and confirmed rewind restores original bytes, including pre-existing uncommitted content. History records the operation. A session without usable capture receives an actionable explanation.
- **rewind-integrity** — Changed-after-capture, missing material, path escape, sensitive files and active writers are handled explicitly without overwriting unrelated data. Failure during apply identifies completed paths and permits safe retry. Doubling unchanged eligible files does not cause their bytes to be recaptured at every checkpoint.

## Scope decisions

Keep tool execution and policy reusable in-process. Preserve published tool entry points and existing session data. Standalone package publication belongs to Phase 14, project MCP changes to Phase 12, and sub-agent delegation to Phase 13. The [design](design.md) defines the proposed defaults for concurrency, job lifetime, question handling and rewind.
