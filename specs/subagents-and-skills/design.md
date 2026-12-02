# Phase 13 design

## Starting point

Reviewed `propio-agent` at `7bb1e612c292b3fea5fe0e73b745beb60e13dc35`, after Phase 12. The skills parser and registry already handle discovery, invocation flags, arguments and frontmatter. Today `Agent.invokeSkill` rejects a fork before materialization. The CLI calls it before submitting an empty parent turn. The model-facing `SkillTool` discards the returned content and reports activation. Both callers need to distinguish inline activation from a completed child result.

`AgentRuntime` already accepts a conversation, provider, tool executor, revisioned tool scope and authorization hook. `modes/policies.ts` has a subagent allowlist helper, but its execute branch returns the profile list directly. Context persistence currently imports the skill record, validates it and renders it into prompts. These are the seams for this phase.

## Foreground child contract

Use one in-process child runtime per accepted invocation. The host supplies a fresh conversation, the current provider/model, applicable workspace instructions, scoped tools, owner identity, cancellation signal and trace sink. Give the child the explicit task or materialized skill and arguments. Keep parent turns, memory, guidance, active skill bodies, scratch state and mutable session handles out of the child. Enforce any restrictions originating from those records independently of their text.

A child shares the authorized workspace, so permitted file operations have ordinary workspace effects. Keep child task lists and deferred MCP selections isolated. Expose an operation backed by session state only when it can honor the child's ownership and lifecycle. Run one foreground delegation at a time per parent and one level deep. On a nested task or fork request, return a diagnostic before allocating another runtime. Apply the parent's run limits and propagate cancellation through provider, approval and tool execution. Settle and release the child before reporting completion. Preserve the existing unknown-outcome recovery behavior for interrupted side effects.

Return a child run ID, terminal status and final text or diagnostic. Use the existing tool-result budget for the text and mark truncation explicitly. Parent rendering, the next provider request, checkpoint and replay may include this envelope. Intermediate assistant messages, tool arguments/results and the materialized skill stay in the child. Deliver a slash result once as a visible conversation outcome. A model tool call returns that result under its original tool-call ID. Keep the inline public invocation contract compatible.

## Tool availability and approval

Use `task` for a single, nonempty delegated instruction. The host controls provider selection, permissions and workspace. Register the tool through normal admission as a foreground operation capable of effects. The existing `task_create`, `task_list` and `task_update` keep their session bookkeeping semantics.

Treat `allowed-tools` as a list of exact tool names, including existing qualified MCP names. Intersect the enabled surface, mode, active parent restrictions and child skill restriction. Omission contributes no restriction. An explicit empty list contributes the empty set. Apply the same rule to inline and forked skills. Document the tightening for empty lists and for active skills in plan/discover mode. Preserve invocation-source flags and parser diagnostics.

Freeze an upper bound at launch and honor subsequent narrowing or revocation before dispatch. Use the same effective scope for schema exposure, deferred MCP discovery/selection and execution. Route every child call, with its actual arguments, through the host's ordinary policy and approval path. Preserve plan-file, read-only command, sandbox, owner and MCP trust constraints. An outer approval cannot satisfy an inner ask. Headless hosts without an approval responder use the existing unresolved-approval behavior and dispatch zero calls requiring approval.

## Skills and saved sessions

The application resolves a skill, checks its source, and materializes it once through the registry. Omitted or inline context follows existing activation. A fork executes the materialized instruction in the child, leaving parent inline state untouched. Use the parent's provider/model and existing model/effort diagnostics. Phase 13 proposes a single default child profile. Report an unsupported named `agent` on a fork before execution so authors can correct it.

Move skill-record ownership and rendering to application/skills integration. Pass rendered instructions and revision metadata through existing neutral context interfaces. Move legacy envelope conversion to the application persistence boundary and preserve readers for v1–v4 snapshots and recovery checkpoints. Reuse existing stable IDs and deterministic fallbacks. An import-boundary check should catch reintroduction of a skill-specific dependency in production context code.

## Trace and verification

Give every child a distinct run ID under the parent's owner. Record the parent run and initiating operation IDs and, for a skill, its invocation ID. The CLI starts an operation for a user-issued fork even when there is no model tool call. Keep retry/resume lineage distinct from parent-child linkage. Record the terminal outcome once. Follow existing capture, redaction and degraded-tracing behavior.

Drive the runtime with a deterministic provider and inspect its actual inputs. Seed parent history, child prompts and intermediate tool results with different markers. Assert the result is present and the private markers are absent from the other conversation, including after save/load. Use a counting executor to prove denied and cancelled calls never dispatch. Include repeated invocations, an approval pending at cancellation, and a simulated crash after an effect. Join exported trace records by ID and check that standard capture omits raw content. Exercise the compiled CLI and installed public entry point without provider credentials.
