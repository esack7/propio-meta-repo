# Phase 9 live observations

The before/after real-model comparison used Anthropic claude-sonnet-5, two trials per four tasks, at agent d999d01 and 1504351 with providers 0.6.0 and 0.7.0 respectively. All eight trials passed on each version. The equivalent scripted schedule also passed 8/8 on each snapshot. The offline eval gate accepts eval-manifest.json.

| Access path | Selected model | Second-request read tokens | Result |
| --- | --- | --- | --- |
| Anthropic | claude-sonnet-5 | 8587 | Positive read on published 0.7.0 |
| OpenAI API | gpt-5.6-luna | 4150 | Positive read on published 0.7.0 |
| Meta | muse-spark-1.1 | 4593 | Positive read on published 0.7.0 |
| OpenRouter | moonshotai/kimi-k2.6 | 4176 | Positive read on published 0.7.0 |
| xAI | grok-4.6 | 9472 | Positive read on local repair candidate |
| ChatGPT plan | gpt-6-luna | 8064 | Positive read on local repair candidate |
| Ollama | qwen3.5:4b-mlx | Unknown | Completed turn with a stable tool reminder after the reference prefix |
| Gemini | gemini-3.8-flash | 9074 | Positive read on packed repair5be35e2 with structured reference and stable tool reminder |
| Cloudflare | @cf/deepseek-ai/deepseek-v4.1-flash-1017 | 10304 | Positive read through prepaid propio gateway on packed signed candidate34446ac |
| Bedrock | us.amazon.nova-2-lite-v1:0 | Unavailable | Owner deferred live validation; selected propio-bedrock / us-west-2 and AWS support case179599373400756 retained for later |

The local repair is signed commit 2a1c0e2ee52c09ddbfd3da24b309a2f55cf4e71b. xAI Chat Completions now requests streaming usage. ChatGPT-plan requests carry stable opaque session affinity. Live retests used the packed repair inside a disposable agent snapshot. The package verifier passed build and test against agent1504351. This candidate is unpublished and has no final factory review yet.

The initial plan and Cloudflare probes and their bounded retries remain recorded. Ollama's original reference-only prompts did not execute the tool; its successful unknown-counter observation uses the separately named tool-instruction variant. These observations do not certify all model combinations.

The global live gate remains unsatisfied. Pending cases and the exact implementation versions are retained in their receipts. The eval manifest covers the exact published implementation used for the paired outcomes, independently of the later provider repair.

## Updated Cloudflare and Gemini configuration retry

The owner authorized another live test after changing payment accounts and models. Both probes used the installed published providers 0.7.0 (e56c51d5e661ecb93482305d560e03754ae20497), the merged agent 1504351337c453fb55ef4dd3735e5dd21a37ae5f, and an 8,192-token synthetic prefix. Original observations remain in their separately named receipts.

- Cloudflare selected `@cf/deepseek-ai/deepseek-v4.1-flash-1017`. The initial run and bounded diagnostic retry failed before tool execution. The diagnostic captured HTTP 403 with Cloudflare error 5035, stating that this model is unavailable on the Workers Free plan for the configured account. Confirm that Workers Paid is active on the account identified by the configuration's accountId. No plan or billing settings were changed by the test.
- Gemini selected `gemini-3.8-flash`. The initial run and bounded diagnostic retry returned a completed response without executing the lookup tool. The diagnostic captured HTTP 200 and SSE text deltas ending with `stop`, zero tool-call deltas and no usage fields. This resolves the previous HTTP 402 symptom for this request, but does not establish tool-turn or caching acceptance. Investigate the long-prefix prompt/tool behavior and streaming usage request before another acceptance run.

Receipts are `cloudflare-updated-config.json`, `cloudflare-updated-diagnostic.json`, `gemini-updated-config.json` and `gemini-updated-diagnostic.json`. The diagnostic wrapper observed HTTP responses without rewriting requests or responses. These are failed acceptance observations and are not added as passing live evidence. Bedrock also remains unselected, so the global live gate is still blocked.

## Gemini repair and second authorized retry

The owner asked for another Cloudflare/Gemini retry and debugging, and referenced Claude session `bff1c7d6-8b7e-4d31-bddf-a38216c303d5` for Bedrock setup. That session records successful SSO setup for profile `propio-bedrock`, region `us-west-2`, and selected `us.amazon.nova-2-lite-v1:0`. Prior Nova calls failed `ValidationException: Operation not allowed` with applied account quotas of zero. AWS support case `179599373400756` was submitted and was work in progress at the end of that session. Bedrock was not called during this Cloudflare/Gemini retry; current AWS case resolution has not been independently checked.

Cloudflare still rejected the configured DeepSeek model with HTTP403/code5035, saying the account is on Workers Free. No billing or plan change was made. Check Workers Paid on the account matching `accountId`; adding a payment method alone has not removed the restriction on the direct Workers AI endpoint used by this adapter.

Gemini's unchanged production retry completed one lookup and two requests but exposed no usage fields. A diagnostic requesting `stream_options.include_usage` revealed actual usage and cache reads, following Google's OpenAI compatibility documentation. The repetitive-word reference also caused inconsistent model behavior, including a text-only `content_filter: OTHER` response. A structured 384-record synthetic reference with a stable tool reminder completed the tool turn and reported9069 second-request reads with that diagnostic option injected. This is retained as diagnostic evidence, separately from production acceptance.

The existing mixed factory run used round12/12 to repair the Gemini request builder and preserve its previously uncommitted validator hardening. Signed providers commit `5be35e28ae279ed03d7dc9cb0fff79ebfbc5a71e` requests streaming usage. Wire tests cover signed tool continuation and missing, zero, and positive compatibility cache reads. All658 provider tests, build, format check and Fallow audit passed. The unpopulated global live manifest still failed, as intended. No gate was weakened and the build-round budget was not reset. Claude's final review and PR handoff remain pending.

The production retest installed the packed signed repair into a disposable copy of merged agent `1504351337c453fb55ef4dd3735e5dd21a37ae5f`. The fetch wrapper observed metadata without rewriting requests or responses. The same structured reference/tool-reminder variant completed one lookup and two requests. The first request reported9077 cache reads, the second9074, and session `/usage` reported18151, all complete. The packed artifact SHA-256 is `25ecfb341c5a51f0996e1e80be7129140d2866454653d52ebc57dbd3e9a19b2d`. Package version0.1.4 is the unbumped source label; the exact commit identifies this unpublished repair. This proves the selected Gemini model on this variant and transport, not every Gemini model or the original repetitive-word prompt.

New receipts: `cloudflare-retry2.json`, `gemini-retry2.json`, `gemini-usage-diagnostic.json`, `gemini-structured-reference-diagnostic.json` and `gemini-production-repair.json`. Existing observations and paired outcomes retain their original commit/version pins. A final coherent evidence manifest, remaining Cloudflare/Bedrock live acceptance and factory review are still required before spec completion.

The exact packed repair passed consumer build and test via the bundled verify-packages helper against agent1504351; see `gemini-repair-package.json`. Its artifact hash matches the live retest artifact.

## Prepaid Cloudflare gateway acceptance

The owner created AI Gateway `propio` and explicitly approved resetting the exhausted factory counter for another12 mixed-profile rounds. The previous12 rounds and journal were archived under the existing run's `budget-resets/20261129T234016Z`; the saved run and branch were reused. Browser inspection verified the gateway is on the configured account, uses Unified billing, has10USD in prepaid credits and has Cache Responses disabled. The reset records do not authorize publication or merging.

Signed providers candidate `34446ac2f74d8d829f1b6f38ccee68ef88e7fb64` adds validated optional `gatewayId` configuration through public createProvider, sends `cf-aig-gateway-id` on requests/continuations/retries, requests streaming usage, and recognizes the exact DeepSeek model's documented implicit caching capability. Omitted gateway configuration keeps direct routing; failures do not silently retry with direct billing. All669 provider tests, build, formatting and Fallow passed. The global default live manifest remains empty and failed as intended. Factory round2 additionally proposed an interleaved-attempt validator check and regression fixture, then stopped blocked; those two edits remain uncommitted for continued factory work.

The local private providers configuration was backed up and only the Cloudflare `gatewayId: propio` field was added, preserving credentials, account, selected model and default provider. This requires the new adapter; published0.7.0 does not consume the field. No subscription upgrade, credit purchase or package publication occurred.

The signed candidate was archived and built in a disposable directory, packed, then installed into the merged agent1504351 snapshot. The live tool-turn test used the structured384-record reference and stable tool reminder previously used for Gemini. Its observer did not rewrite requests/responses. DeepSeek completed exactly one lookup and two requests, bothHTTP200, both carrying the selected gateway header. First-request cache reads were0; second-request and session reads were10304, complete. Both gateway responses reported cf-aig-cache-status MISS, separating model prompt-cache reuse from gateway response caching. Sanitized log IDs and measurements are retained in `cloudflare-gateway-production.json`.

The packed artifact SHA-256 is `0a5720454537c672dff88d8f5e0e8401ee817c13baf1a1e834274face7f31f57`. The bundled package verifier independently passed consumer build and test at the exact providers/agent commits and produced the same artifact hash; see `cloudflare-gateway-package.json`. Version0.1.4 is the source pack label; this candidate remains unpublished. Earlier direct-route403 failures are retained as historical diagnostics. Gemini's prior production success remains pinned to5be35e2. Bedrock AWS quota approval, a final coherent commit-pinned live manifest and final factory review/PR are still outstanding.

The preserved round2 validator hardening passed all20 focused phase9Evidence tests after the factory stopped; those source edits remain uncommitted for the next factory continuation.

## Owner-deferred Bedrock validation

The owner explicitly postponed Bedrock validation on 2026-11-29. No new AWS call or case-status check was made for this documentation update. The selected profile/model/region and reported quota blocker remain recorded in the [Bedrock follow-up](../../follow-ups/bedrock-live-validation.md), together with the procedure and evidence needed to validate later. Resume live validation when the owner asks. This scheduling decision leaves Bedrock acceptance pending and does not change the strict gate or the existing successful receipts.
