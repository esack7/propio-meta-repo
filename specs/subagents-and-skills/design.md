# Phase 13 design

## Starting point

Reviewed `propio-agent` at `7bb1e612c292b3fea5fe0e73b745beb60e13dc35`, after Phase 12. The skills parser and registry already handle discovery, invocation flags, arguments and frontmatter. Today `Agent.invokeSkill` rejects a fork before materialization. The CLI calls it before submitting an empty parent turn. The model-facing `SkillTool` discards the returned content and reports activation. Both callers need to distinguish inline activation from a completed child result.

`AgentRuntime` already accepts a conversation, provider, tool executor, revisioned tool scope and authorization hook. `modes/policies.ts` has a subagent allowlist helper, but its execute branch returns the profile list directly. Context persistence currently imports the skill record, validates it and renders it into prompts. These are the seams for this phase.

## Foreground child contract

Use one in-process child runtime per accepted invocation. The host supplies a fresh conversation, the current provider/model, applicable workspace instructions, scoped tools, owner identity, cancellation signal and trace sink. Give the child the explicit task or materialized skill and arguments. Keep parent turns, memory, guidance, active skill bodies, scratch state and mutable session handles out of the child. Enforce any restrictions originating from those records independently of their text.

A child shares the authorized workspace, so permitted file operations have ordinary workspace effects. The child runtime owns the one-level nesting check and the result format for both delegation entry points. Run one foreground delegation at a time per parent. Reject nested tasks and forks before allocating another runtime. Propagate parent cancellation through provider calls, pending approvals, operator questions and tool execution. Settle and release the child before reporting completion. Preserve the existing unknown-outcome recovery behavior for interrupted side effects.

Each delegated task or forked skill starts a fresh iteration counter at zero and uses the enclosing turn's configured maximum. The parent counts the model round that requests delegation once. Each subsequent child iteration advances only that child's counter. When the child returns, the parent resumes with the rounds it had left after requesting delegation. A user-issued fork follows the same child-counter rule. Provider output-token and context-window limits continue to apply per request. If the child reaches its own limit before producing a final answer, return its run ID, terminal status `limit_reached` and a bounded diagnostic. Keep partial assistant text and intermediate tool results in the child. A final answer completed on the last permitted iteration is a success.

Return a child run ID, terminal status and final text or diagnostic. Use the existing tool-result budget for the text and mark truncation explicitly. Parent rendering, the next provider request, checkpoint and replay may include this envelope. Intermediate assistant messages, tool arguments/results and the materialized skill stay in the child. Deliver a slash result once as a visible conversation outcome. A model tool call returns that result under its original tool-call ID. Keep the inline public invocation contract compatible.

## Tool availability and approval

Use `task` for a single, nonempty instruction. Give it the model-facing description “Delegate one instruction to a child and wait for its result.” The host controls provider selection, permissions and workspace. Register the tool through normal admission as a foreground operation capable of effects.

Treat `allowed-tools` as a list of exact tool names, including existing qualified MCP names. Intersect the enabled surface, mode, active parent restrictions and child skill restriction. Omission adds no restriction. For a fresh inline or forked invocation in any mode, an explicit empty list exposes zero schemas and denies even a direct call to `mcp_discover_tools`. For nonempty scopes, retain Phase 12 discovery when the filtered catalog needs deferred schemas. The helper lists and selects only eligible tools, and selection grants no approval. Document the change for fresh empty lists and for active skills in plan/discover mode. Preserve invocation-source flags and parser diagnostics.

Freeze an upper bound at launch and honor subsequent narrowing or revocation before dispatch. Use the same effective scope for schema exposure, deferred MCP discovery/selection and execution. Route every child call, with its actual arguments, through the host's ordinary policy and approval path. Preserve plan-file, read-only command, sandbox, owner and MCP trust constraints. An outer approval cannot satisfy an inner ask. Headless hosts without an approval responder use the existing unresolved-approval behavior and dispatch zero calls requiring approval.

| Child tool or operation | Behavior within the inherited ceiling |
| --- | --- |
| `bash` | Allow foreground commands through normal argument-level checks. Reject managed job starts (`background: true`) and job status/stop calls before accessing a job registry, including calls with a valid parent job ID. |
| `task_create`, `task_list`, `task_update` | Start with an empty child task list. Parent and sibling lists are inaccessible. |
| Deferred MCP discovery and selection | Keep selections local to the child. Enforce the current filtered catalog at discovery and again at dispatch. |
| `ask_operator` | Use a host-supplied child-scoped question channel. Without one, return the existing `unavailable` outcome immediately. Treat an answer as conversation data. Approval still follows the tool authorization path. |
| `skill` | Permit an eligible inline skill in the child's conversation. Its allowlist further narrows that child. Reject a fork from the child before creating another run. |
| `task` | Reject nested delegation at the child runtime boundary, including a direct call. |

## Skills and saved sessions

The application resolves a skill, checks its source, and materializes it once through the registry. Omitted or inline context follows existing activation. A fork executes the materialized instruction in the child, leaving parent inline state untouched. Use the parent's provider/model and existing model/effort diagnostics. Phase 13 proposes a single default child profile. Report an unsupported named `agent` on a fork before execution so authors can correct it.

Move skill-record ownership and rendering to application/skills integration. Pass rendered instructions and revision metadata through existing neutral context interfaces. Move legacy envelope conversion to the application persistence boundary and preserve readers for v1–v4 snapshots and recovery checkpoints. Reuse existing stable IDs and deterministic fallbacks. An import-boundary check should catch reintroduction of a skill-specific dependency in production context code.

Versions 1 and 2 contain no saved skill invocations. For an already-active invocation in a v3/v4 snapshot or equivalent legacy recovery record, interpret an empty `allowedTools` as an omitted restriction, preserving its historical behavior. Keep the original invocation identity, including the deterministic fallback derived from legacy data. Version newly written invocation data so snapshots and recovery can distinguish legacy semantics from a fresh explicit empty list. Verify both histories through restore, save and a second restore. Reinvoking the same skill reads its current frontmatter and applies the fresh-invocation rule.

## Trace and verification

Give every child a distinct run ID under the parent's owner. Record the parent run and initiating operation IDs and, for a skill, its invocation ID. The CLI starts an operation for a user-issued fork even when there is no model tool call. Keep retry/resume lineage distinct from parent-child linkage. Record the terminal outcome once. Follow existing capture, redaction and degraded-tracing behavior.

Drive the runtime with a deterministic provider and inspect its actual inputs. Seed parent history, child prompts and intermediate tool results with different markers. Assert the result is present and the private markers are absent from the other conversation, including after save/load. Use a counting executor to prove denied and cancelled calls never dispatch. Include repeated invocations, an approval pending at cancellation, and a simulated crash after an effect. Join exported trace records by ID and check that standard capture omits raw content. Exercise the compiled CLI and installed public entry point without provider credentials.
