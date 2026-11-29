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
| Gemini | gemini-3.8-flash | Unavailable | Updated-config retry accepted (HTTP 200), but no tool calls or usage counters |
| Cloudflare | @cf/deepseek-ai/deepseek-v4.1-flash-1017 | Unavailable | Updated-config retry rejected with HTTP 403 / code 5035: Workers Free plan |
| Bedrock | Unselected | Unavailable | Requires AWS profile, model and region selection |

The local repair is signed commit 2a1c0e2ee52c09ddbfd3da24b309a2f55cf4e71b. xAI Chat Completions now requests streaming usage. ChatGPT-plan requests carry stable opaque session affinity. Live retests used the packed repair inside a disposable agent snapshot. The package verifier passed build and test against agent1504351. This candidate is unpublished and has no final factory review yet.

The initial plan and Cloudflare probes and their bounded retries remain recorded. Ollama's original reference-only prompts did not execute the tool; its successful unknown-counter observation uses the separately named tool-instruction variant. These observations do not certify all model combinations.

The global live gate remains unsatisfied. Pending cases and the exact implementation versions are retained in their receipts. The eval manifest covers the exact published implementation used for the paired outcomes, independently of the later provider repair.

## Updated Cloudflare and Gemini configuration retry

The owner authorized another live test after changing payment accounts and models. Both probes used the installed published providers 0.7.0 (e56c51d5e661ecb93482305d560e03754ae20497), the merged agent 1504351337c453fb55ef4dd3735e5dd21a37ae5f, and an 8,192-token synthetic prefix. Original observations remain in their separately named receipts.

- Cloudflare selected `@cf/deepseek-ai/deepseek-v4.1-flash-1017`. The initial run and bounded diagnostic retry failed before tool execution. The diagnostic captured HTTP 403 with Cloudflare error 5035, stating that this model is unavailable on the Workers Free plan for the configured account. Confirm that Workers Paid is active on the account identified by the configuration's accountId. No plan or billing settings were changed by the test.
- Gemini selected `gemini-3.8-flash`. The initial run and bounded diagnostic retry returned a completed response without executing the lookup tool. The diagnostic captured HTTP 200 and SSE text deltas ending with `stop`, zero tool-call deltas and no usage fields. This resolves the previous HTTP 402 symptom for this request, but does not establish tool-turn or caching acceptance. Investigate the long-prefix prompt/tool behavior and streaming usage request before another acceptance run.

Receipts are `cloudflare-updated-config.json`, `cloudflare-updated-diagnostic.json`, `gemini-updated-config.json` and `gemini-updated-diagnostic.json`. The diagnostic wrapper observed HTTP responses without rewriting requests or responses. These are failed acceptance observations and are not added as passing live evidence. Bedrock also remains unselected, so the global live gate is still blocked.
