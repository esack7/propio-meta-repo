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
| Gemini | gemini-3.5-flash | Unavailable | Service returned HTTP 402 before tool execution |
| Cloudflare | @cf/qwen/qwen3.8-27b | 0 | Original and larger-prefix retry completed, with zero reported reads |
| Bedrock | Unselected | Unavailable | Requires AWS profile, model and region selection |

The local repair is signed commit 2a1c0e2ee52c09ddbfd3da24b309a2f55cf4e71b. xAI Chat Completions now requests streaming usage. ChatGPT-plan requests carry stable opaque session affinity. Live retests used the packed repair inside a disposable agent snapshot. The package verifier passed build and test against agent1504351. This candidate is unpublished and has no final factory review yet.

The initial plan and Cloudflare probes and their bounded retries remain recorded. Ollama's original reference-only prompts did not execute the tool; its successful unknown-counter observation uses the separately named tool-instruction variant. These observations do not certify all model combinations.

The global live gate remains unsatisfied. Pending cases and the exact implementation versions are retained in their receipts. The eval manifest covers the exact published implementation used for the paired outcomes, independently of the later provider repair.
