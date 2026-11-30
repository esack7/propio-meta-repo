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
| `coverage-evidence` | propio-providers | Reconcile the README with sanitized live receipts and paired outcome reports from the integrated implementation. Gate the final handoff on actual evidence for the supported paths. |

Each row is one PR. The [delivery record](delivery.json) maps dependencies and criteria to focused commands. New test paths there name suites to deliver with their slices. Normal checks are local and credential-free. The evidence gate consumes sanitized results from explicitly selected live runs. Collect those results before reviewing the final slice. Record remaining access gaps as blocked with a next action. [Verification procedure](design.md#evidence-and-rollout)

## Deferred validation

On 2026-11-29, the owner postponed Bedrock live validation. The [Bedrock follow-up](follow-ups/bedrock-live-validation.md) records the selected AWS profile/model/region, support case, resume procedure and required acceptance evidence. Keep it pending in `delivery.json`; resume probes when the owner asks. This deferral does not certify the whole spec or remove Bedrock from the strict evidence gate.
