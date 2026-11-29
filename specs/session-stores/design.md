# Session storage and recovery

## Starting point

The planning baseline is `propio-agent` commit `333d016`. The CLI already lists and loads workspace snapshots through `src/sessions/sessionHistory.ts` and `sessionCommands.ts`. Its index distinguishes saved snapshot IDs, runtime session IDs and recovery entries. The application codec preserves conversation state and CLI metadata. `recoveryJournal.ts` records a baseline and incremental changes. Phase 8 should extend these paths so legacy sessions and slash-command callers share the recovery fixes.

`AgentSession` emits numbered JSON records. Its in-memory log supports reading after a cursor, and `src/ui/replaySession.ts` renders recorded events. `JsonlTraceJournal` implements the existing trace sink. Protocol records, model context and diagnostic traces serve different readers. For example, a protocol error retains its name and message, and a prompt plan retains a summary. Neither contains enough information to reconstruct the next model request.

## Store contracts and ownership

Expose injectable contracts through named public package exports. Open a store handle with an explicit opaque owner and logical session identity. Scope listing and latest selection by owner and workspace. Bind snapshot writes, event appends, trace writes and recovery to that handle. Keep CLI path discovery at the application boundary. Provide memory implementations for embedding and file adapters over the existing layout. Exercise the contracts from a standalone consumer as well as through the CLI.

Use the existing normalized event envelope and strict cursor semantics. Persist a session sequence across restarts. When a trace describes the same event, retain its session sequence so diagnostics can be correlated across turns while existing per-run trace ordering and offline readers keep working. Trace capture settings still control diagnostic content. Session persistence and replay must work with tracing disabled.

## File lifecycle and writer ownership

Resolve saved aliases and recovery entries to the underlying session before acquiring a writer. Use a cross-process exclusive lock whose ownership is released on process death; file existence or age alone cannot establish ownership. Acquire before the first mutation, including cleanup or index repair. Apply the same rule on new, continued and interactively loaded sessions. If a session switch fails, the current session remains usable. Readers of completed traces can still inspect them. Concurrent saves for distinct sessions must preserve both index entries.

Keep atomic snapshot replacement, validated identifiers and private session data paths. Append event records incrementally; avoid rewriting the full transcript on each append. Persist the last covered event sequence with the checkpoint and validate it on reopen. Recovery may use the verified prefix of a torn final append. Report interior corruption or inconsistent checkpoint positions with the affected session and preserve recoverable data. If recording fails while a live turn continues, expose the gap on resume so partial replay cannot appear complete.

## Restore and resume

Load the newest coherent state for the chosen session, including a newer crash checkpoint when present. For `--continue`, order resumable sessions within the current workspace by saved activity, using a stable ID tie-break. An explicit ID always selects that session or returns an error. Keep the current semantics of `/session load` and `/session recover`. For legacy state with no event log, restore the supported snapshot and identify where numbered recording begins.

Restore the model's structured context through the application codec and recovery journal. Restore session grants with the existing policy machinery so current deny rules still apply. Track accepted queued input by identity and delivery state. Return undelivered input to the operator on restart; a historical approval request never grants permission for a new action. Render replay through the existing UI renderer before enabling new submissions. Replay consumes only validated records.

Checkpoint completed tool results by call ID. Treat a crash between dispatch and durable result recording as an uncertain outcome. Surface it as interrupted and require a new operator action before any retry. No storage protocol here can guarantee exactly-once external side effects across that crash window.

## Verification fixtures

Use temporary workspace roots and deterministic local providers. Capture requests at the model boundary after restart and compare messages and tool-call IDs. Count real fixture tool invocations externally so a new process cannot reset the counter. Kill a child after an acknowledged result and again while a separate call is pending. Synchronize on observable checkpoints instead of sleeps. Race two child writers behind a barrier and compare file contents after the loser exits. Run replay fixtures across two turns, incremental cursors, normalization losses and an interrupted final turn. Exercise the built CLI for flag parsing, workspace selection, restoration and rendering.

## Findings from scoped-stores review

The first slice was approved at `cac82261`. Carry these findings into the remaining planned slices.

- `durable-history` must avoid reparsing the full event file on every append or sequence lookup. Exercise increasing log sizes to show append cost stays proportional to the new data after initialization.
- Recover the valid prefix of a torn final JSONL record before reading its last sequence or appending further events.
- Assess snapshot fsync before atomic rename when establishing the durable checkpoint boundary.
- Use a consistent code-unit comparison for session ID tie-breaks in listing and latest selection.
- The public consumer test runs a TypeScript build. Keep the standalone export check while keeping repeated builds within the existing CI budget.

[Claude review](https://github.com/esack7/propio-agent/pull/127#issuecomment-7151148088)

## Durable-history review and resolution

The candidate at `8f7cab179b74184433a83f6a937a7aebd53fd9e1` passed all seven configured checks. Claude requested changes at the configured 12-round limit. The retained factory run is `.factory-runs/durable-history/run-gqex5q0d`.

1. Under the index lock, rebuild a missing or corrupt index before saving a snapshot. Verify that old and new snapshots both remain discoverable after the save.
2. Replace the append-cost test's ineffective ESM filesystem spies with instrumentation that observes the implementation's calls, or a behavioral test that detects rereading historical bytes.
3. Inject an append failure during a live turn. Confirm the turn completes, reopened storage reports partial replay coverage, and session load presents that warning.
4. Resolve the scope of changes to MCP child cleanup and startup timeouts. Explain the demonstrated dependency on them or deliver them separately with dedicated cleanup evidence.

Carry forward the review's remaining observations. Strengthen writer-loss checks to compare all session data, document the mandatory os-lock runtime dependency in release notes, assess event-log and lock-file retention, and reconcile replay with checkpoint coverage in restore-checkpoint. cli-resume must test the actual terminal replay callback.

The full review rationale is retained in the run's `round-12/reviewer-response.json`. The factory left durable-history blocked pending these repairs and a fresh review.

The owner renewed the budget by 12 rounds, retaining the run history as rounds 13–24. The factory repaired the required findings, passed all seven checks, and obtained Claude approval in round 16 at `54d66d4024e0ce2308d03dc082b46629e3a638cd`. PR 128 contains the reviewed candidate. The MCP product cleanup change was reverted; the remaining test-only startup allowance is explained in the PR.

Carry the approved review's follow-ups into the remaining slices. Handle protocol-log faults without losing the conversation checkpoint, catch exit-save lock failures, distinguish empty new sessions from legacy coverage, assess lock and event-log retention, and exercise the CLI's actual replay callback. Writer locking now requires os-lock for all CLI modes and is documented in the README and PR. Checkpoint reconciliation with recorded events belongs to restore-checkpoint.

[Approved review](https://github.com/esack7/propio-agent/pull/128#issuecomment-7152653967)

## Restore-checkpoint handoff

Claude approved `c887473b21c58653a4c8908b3754b44fda48c0a2` after all six configured checks passed. The suite includes a child killed before and after an uncertain tool call, with invocation counts stored outside the process. The restore test captures model messages and checks context, grants, mode and guidance.

For cli-resume, clarify that a selected snapshot may be upgraded to the same runtime session's newer checkpoint, and that supplying sessionsDir enables journals without createTraceRun. Exercise the CLI terminal replay callback and startup selection. Consider a warning and saved-snapshot fallback when a recovery journal has no coherent baseline, test normal saved snapshots with unresolved tool calls, and retain the existing deny-rule coverage when restoring grants. Repeated recovery currently has same-process re-import coverage plus a child-to-parent restart; an additional full restart strengthens the evidence.

The review also notes fsync cost at checkpoint boundaries, retention of event logs and lock files, and the overlapping recovered/undelivered guidance queues. The test-only MCP changes address repeated startup/process-observation flakes with behavioral assertions intact.

[Approved review](https://github.com/esack7/propio-agent/pull/129#issuecomment-7153356679)

## CLI resume handoff

Claude approved `699b28311ed321c13b9db12dce5a775960029599` after all five local checks passed (3,036 tests across 173 suites). Built-CLI fixtures produce conversation/tool activity and resume after closed stdin or SIGKILL. They verify replay before input, no additional requests, marker cleanup and pruning. Fresh-process error and writer-conflict tests cover startup diagnostics. PR 130 is the final planned slice.

The first Node 24 CI attempt failed in the existing OpenAI credential-lock cross-process test. A retry of failed jobs on the identical reviewed commit passed. The factory reused the saved review and promoted the same PR.

Retain these observations for maintenance. The built-CLI fixtures stop after replay; a subsequent model request after restore is proven by the preceding Agent tests. Interactive /exit and queued-guidance startup coverage could be strengthened. Consider sharing TypeScript builds across consumer suites to reduce test time, and revisit MCP fixture startup allowances once build load is lower. Saved-snapshot and recovery ties currently compare deterministic file identifiers. Improve an error that says resume failed if replay throws after successful import. Event-log and lock-file retention and checkpoint fsync cost remain open maintenance items. Sandbox sessions have a separate workspace identity.

[Approved review](https://github.com/esack7/propio-agent/pull/130#issuecomment-7248650119)
