# Coverage-evidence handoff

This handoff covers the nine non-Bedrock modes. Bedrock remains in the separately blocked `bedrock-validation` slice; the full spec is incomplete until that slice verifies. The default full live gate still requires all ten modes.

## Frozen implementation

- Providers: `b266f4056017880271d8213cb2947e686f8cf477` (source package label `0.1.4`, unpublished).
- Agent: `1504351337c453fb55ef4dd3735e5dd21a37ae5f`.
- Packed artifact SHA-256: `f90dc86e7add58648d7931ce17678928b2d4036135418bac9d97e8341fae3d6d`.
- Baseline agent: `d999d01f0f16d042684cb9f997a03be854a85c5e`, with published providers `0.6.0`.
- All current receipts came from that exact packed provider installed in a disposable copy of the agent snapshot. No historical receipt was relabeled. The packed verifier produced the identical artifact.
- Runtime adapter code is unchanged between the earlier gateway candidate `34446ac` and this candidate; the final changes add scoped evidence validation and documentation.

## Live observations

| Access mode | Selected model | Second-request reads | Session reads |
| --- | --- | --- | --- |
| anthropic | `claude-sonnet-5` | 14274 | 14274 |
| ollama | `qwen3.5:4b-mlx` | Unknown | Unknown |
| openrouter | `moonshotai/kimi-k2.6` | 10096 | 10096 |
| openai-api | `gpt-5.6-luna` | 10068 | 10068 |
| openai-plan | `gpt-6-luna` | 9984 | 9984 |
| meta | `muse-spark-1.1` | 10481 | 10481 |
| gemini | `gemini-3.8-flash` | 9074 | 18156 |
| xai | `grok-4.6` | 11264 | 12416 |
| cloudflare | `@cf/deepseek-ai/deepseek-v4.1-flash-1017` | 10304 | 20544 |

Every mode completed exactly one harmless lookup and two logical requests through production AgentRuntime, provider tracing, a disposable journal and session `/usage`. Eight observable paths reported complete positive second-request reads. Ollama completed with cache counts unavailable, correctly preserved as unknown rather than zero. That endpoint limitation is explicitly recorded.

Most runs used a fixed structured 384-record reference plus a stable tool reminder. Ollama used the named 1,024-reference-prefix/tool-reminder variant. The same instructions and tools were retained across each tool turn. These receipts verify only the named model/mode/scenario combinations. Cloudflare uses the configured prepaid `propio` gateway; gateway response caching was verified disabled. Native checkpoints and selected provider affinity controls came from the actual adapter path.

## Outcome comparisons

The two-trial/four-task scripted and Anthropic `claude-sonnet-5` real-model candidates each passed 8/8 against the corresponding recorded pre-change 8/8 baseline. Configurations and schedules are compatible, with zero overall and per-task percentage-point regression. Pair files embed the original baseline reports and the new candidate reports; the original baseline identities and dates are preserved.

## Checks and limitations

- Provider checks: 674 tests, build, formatting and Fallow passed at the frozen candidate.
- Both scoped live and eval gates accept `manifest.json`; the full live gate still rejects it because Bedrock is absent.
- Packed consumer build/test passed on one unchanged-artifact retry. The initial attempt passed 3,064 tests but failed the MCP boundary fixture `disables a pending connection and cleans up its child` with `Fixture did not reach expected state`. The failure and passing retry are both retained. The retry ran after local inference completed; no source, fixture or timeout was changed. Treat this as an observed intermittent test concern, not a hidden clean first pass.
- No Bedrock request, subscription upgrade, new credit purchase or package publication was performed. The new adapter repairs remain unpublished; published providers `0.7.0` do not contain them.
- Source review, GitHub CI and owner merge approval are separate from these operator observations. This file does not certify whole-spec completion.

## Reproduce offline checks

Run from the provider worktree:

```sh
node scripts/verify-phase9-evidence.mjs live-non-bedrock ../../evidence/coverage-evidence/manifest.json
node scripts/verify-phase9-evidence.mjs eval ../../evidence/coverage-evidence/manifest.json
```

`manifest.json` pins every sanitized artifact by SHA-256 and explicitly names the sole Bedrock deferral.

## Review handoff

[Providers PR #23](https://github.com/esack7/propio-providers/pull/23) is ready at the frozen commit. [Claude source/test approval](https://github.com/esack7/propio-providers/pull/23#issuecomment-7265150363) records that external evidence was outside its file-access boundary. Operator handoff assertions checked the exact manifest pins, all eight positive rows and Ollama as the sole unavailable row. [Post-description CI](https://github.com/esack7/propio-providers/actions/runs/46328176832) passed at the reviewed SHA. The owner decides merging; source repairs remain unpublished and Bedrock remains deferred. See `handoff.json` for the final observed state.

## Merge verification

PR #23 merged on2026-11-30 UTC at `4c0ac74e76a1fd07c3bae0db40434f910968aa98`, with reviewed head `b266f4056017880271d8213cb2947e686f8cf477`. Factory verified the exact PR-head merge proof and recorded `coverage-evidence` as verified. Eight of nine delivery slices are verified. The separate `bedrock-validation` slice remains owner-deferred; the spec is still incomplete and no AWS validation was started.

The [automatic main build](https://github.com/esack7/propio-providers/actions/runs/46328644216) passed. The registry still reports providers0.7.0 from e56c51d at this handoff. These source repairs need a separately authorized package release and agent dependency adoption for normal installation.
