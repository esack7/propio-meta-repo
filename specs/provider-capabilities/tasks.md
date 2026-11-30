# Delivery slices

| Slice | Repository | Deliverable |
| --- | --- | --- |
| `capability-contract` | propio-providers | Extend the public contracts, implement tool-choice and output-limit handling, and exercise baseline capabilities for each built-in adapter through the factory. |
| `cache-checkpoints` | propio-providers | Implement Anthropic and Bedrock cache boundaries and associated measurements. |
| `responses-caching` | propio-providers | Implement and test OpenAI API, ChatGPT plan and Meta independently, including continued tool calls. |
| `routed-caching` | propio-providers | Cover Gemini, OpenRouter, xAI and Cloudflare on their existing transports, including affinity, explicit cache references and fallback. |
| `adapter-matrix` | propio-providers | Fix Ollama endpoint isolation, complete the exhaustive matrix, document current evidence and provide model-selectable opt-in probes. This commit supplies the provider candidate for agent adoption. |
| `stable-agent-prefix` | propio-agent | Capture the Phase 6 baseline first. Adopt the provider package, split stable and volatile prompt content, and prove the boundary survives two real agent-loop iterations with a fixture transport. |
| `cache-usage` | propio-agent | Exercise the journal-to-/usage path across hits, misses, retries and missing metrics. Deliver the end-to-end live tool-turn probe and repeat the Phase 6 outcomes comparison. |
| `coverage-evidence` | propio-providers | Reconcile the README with sanitized live receipts for all nine non-Bedrock access modes and paired outcome reports from the integrated implementation. Gate this handoff on those records. |
| `released-provider-adoption` | propio-agent | Adopt the newly published provider repair in package.json and npm-shrinkwrap.json, document gateway configuration, and verify the exact registry dependency against the agent. |
| `bedrock-removal` | propio-providers | Replace deferred validation with removal of Bedrock adapter/config/SDK and support claims; retain nine supported access modes in the strict evidence gate and preserve historical evidence. |
| `bedrock-removal-adoption` | propio-agent | After producer merge and separately authorized release, adopt the Bedrock-free artifact, remove agent-specific Bedrock behavior/docs, and verify packed and published compatibility. |

Each row is one PR. The [delivery record](delivery.json) maps dependencies and criteria to focused commands. New test paths there name suites to deliver with their slices. Normal checks are local and credential-free. The evidence gate consumes sanitized results from explicitly selected live runs. Collect those results before reviewing the final slice. Record remaining access gaps as blocked with a next action. [Verification procedure](design.md#evidence-and-rollout)

## Historical deferral (superseded)

On 2026-11-29, the owner moved postponed Bedrock live validation into the additional `bedrock-validation` slice so `coverage-evidence` can continue. The [Bedrock follow-up](follow-ups/bedrock-live-validation.md) records the selected AWS profile/model/region, support case, resume procedure and required acceptance evidence. Keep that slice blocked in `delivery.json` until the owner resumes it. The default full live gate still covers all ten modes; explicit slice checks cover the nine non-Bedrock modes or Bedrock alone. Whole-spec verification requires both slices.

## Current scope decision

The owner replaced Bedrock deferral with removal. The historical paragraph above and original slice deliverables describe earlier commits, not current requirements. The unstarted validation plan is retained in [the retired plan](follow-ups/bedrock-validation-retired.json); it is no longer an acceptance prerequisite. Run `bedrock-removal` with the mixed profile and a ready PR. After owner merge and separately authorized provider publication, run `bedrock-removal-adoption` with the same profile. Preserve the nine verified slices and all receipt pins. No AWS calls or infrastructure cleanup. Verify both removal slices before certifying Phase 9; no AWS approval is required.

## Verification complete

All11 delivery slices are verified after PR134 merged at `da6faae6d10f4fae71fb8e9b29836bdd3a5b2ba7`. Main CI and fresh packed/published provider compatibility checks passed at the integrated consumer commit; published mode installed providers0.9.0. See [final verification and merge evidence](evidence/bedrock-removal-adoption/merge.json). There are no acceptance gaps or AWS access prerequisites. Historical live receipts retain their original commit/model pins; no new paid probes were needed for removal. Worktree cleanup remains a separate close-spec milestone.
