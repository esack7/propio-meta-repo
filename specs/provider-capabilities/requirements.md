# Phase 9 · Provider capabilities and prompt caching

An agent taking a second model step after a tool result should reuse the unchanged instructions on every eligible provider. A user should be able to tell whether that step read cached tokens. Phase 9 builds on the Phase 6 outcome evaluations and includes the Ollama endpoint isolation finding from the Phase 5 spike. [Roadmap](../maturity-audit-roadmap/design.md#provider-capabilities) · [Outcome evaluations](../outcome-evals/requirements.md) · [Spike finding](../chat-server-spike/findings.md)

## Acceptance

| ID | Observable result |
| --- | --- |
| contract | Every built-in adapter describes tool calling, parallel tool calls, exposed reasoning, prompt caching, structured output and usage for the selected model and transport. Existing provider implementations, request callers and configurations remain usable. Unknown capability has an explicit consumer fallback. |
| options | A caller can request tool choice, a positive output-token limit and typed provider-specific options. Supported controls reach the selected wire API. Invalid values, mismatched options and unsupported explicit requests have actionable errors before submission. Omitted options preserve existing defaults. |
| checkpoints | Anthropic Messages and eligible Bedrock Converse models receive a checkpoint at the last stable block. Fixtures cover model restrictions, changing runtime content and the native read/write counters. |
| responses | OpenAI API, OpenAI ChatGPT-plan access and Meta each have independent request, continuation, capability and usage coverage. Supported OpenAI models can use automatic or explicit caching. Meta supports automatic prefixes and its documented routing and retention hints. The selected OpenAI account and billing mode survive a cache miss, rejection or retry. |
| routed | Gemini, OpenRouter, xAI and Cloudflare each implement their applicable controls and reported metrics on Propio's actual transports. The matrix covers implicit reuse, explicit references or breakpoints, routing affinity, and unknown or changed upstream routes. |
| local | Two Ollama instances with different explicit endpoints each reach their own endpoint under conflicting OLLAMA_HOST and IS_SANDBOX. Construction and use preserve process environment. The capability accurately describes available cache controls and measurements. |
| matrix | A factory-driven coverage test and the providers README account for every adapter and OpenAI access mode. Each row identifies model/transport conditions, request controls, usage visibility and verified or experimental status with the scope of the evidence. |
| prefix | Two production agent iterations separated by a tool result emit byte-identical stable instructions and unchanged tool definitions, even as runtime context changes. Changed instructions or tool schemas take effect on the next request. All routes retain instruction roles, current runtime context and prompt-budget behavior. |
| usage | Per-attempt observed cache reads and writes survive streaming, retries, tracing and session /usage. A reported zero, a missing field and a positive count render distinctly, including when reading a legacy journal. Cache categories never inflate total tokens. |
| live-cache | For each supported adapter path with observable cache reads, a representative eligible model shows a positive second-iteration read in a real tool turn and in the same session's /usage. For paths with unavailable counters, record the endpoint limitation and demonstrate unknown usage. Document skipped or unsuccessful live cases as pending. |
| outcomes | Against a recorded pre-change baseline, Phase 6 reports on identical fixtures, schedules and selected model configuration show no reduction in per-task or overall pass rate. Credential-free scripted trials also pass. |

The providers package owns the contract, wire formats and measurements. The agent owns prompt composition, session usage and the evaluation gate. Provider selection for this spec is recorded in [repos.txt](repos.txt). Pricing, server-side product changes and new provider integrations are outside Phase 9.
