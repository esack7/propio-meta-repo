# Retired Bedrock live validation

**Superseded:** The owner subsequently requested removal of the unused Bedrock provider instead of deferral. AWS access is not a prerequisite for Phase 9 or later phases. The unstarted validation slice/criterion are archived in [the retired plan](bedrock-validation-retired.json); implement the removal and agent adoption slices in delivery.json. A future Bedrock addition requires a new spec and authorization, not automatic resumption of these instructions. No Bedrock validation passed.

## Historical record (not instructions to execute)

On 2026-11-29, the owner explicitly postponed Bedrock validation and then moved it into the additional `bedrock-validation` delivery slice so `coverage-evidence` can proceed. Resume live calls when the owner asks to validate Bedrock later. Do not automatically retry probes or poll AWS while this work is deferred. The authoritative slice status is in [delivery.json](../delivery.json).

## Known setup and blocker

| Item | Recorded selection |
| --- | --- |
| AWS profile | `propio-bedrock` (IAM Identity Center / SSO) |
| Region | `us-west-2` |
| Selected model | `us.amazon.nova-2-lite-v1:0` |
| Configured backup model | `us.amazon.nova-pro-v1:0`; using it for a live run needs an explicit selection |
| Provider configuration | The `bedrock` entry in the private `~/.propio/providers.json` |
| AWS support case | `179599373400756` |
| Case subject | Bedrock inference quotas applied at 0 in us-west-2 (Operation not allowed) - request defaults for Nova |
| Setup history | Claude session `bff1c7d6-8b7e-4d31-bddf-a38216c303d5` |

The setup session recorded successful SSO authentication, but Nova calls returned `ValidationException: Operation not allowed`. The selected Nova 2 Lite quota was zero; a blanket claim about all model quotas is not established. The later session records AWS declining model access at that time, without a specific account diagnosis or approval date. This is the recorded support response, not a new independent AWS check. There is no passing Bedrock live receipt.

The implementation has credential-free Bedrock request, checkpoint, usage and session-accounting coverage. Those fixtures do not establish live model availability or prompt-cache reuse. Bedrock remains experimental for this selected account/model/region combination.

## Resume procedure

1. Check the AWS response and confirm usable Bedrock inference quotas for the selected region and Nova inference profile. Record what AWS actually changed. Preserve any remaining account or model rejection as pending evidence.
2. Renew the selected SSO session if necessary:

   ```sh
   aws sso login --profile propio-bedrock
   ```

3. Freeze the exact providers producer commit and agent consumer commit to test. Build and verify the packed provider artifact against that agent using the bundled `verify-packages` helper. A new release or source change requires its own dependency and artifact pins.
4. From that built agent checkout, run the integrated tool-turn probe with a private, single-provider config object matching the selected `bedrock` entry. The CLI does not take the full providers-list configuration:

   ```sh
   AWS_PROFILE=propio-bedrock node scripts/cache-usage-probe.mjs \
     /private/path/bedrock-provider.json \
     us.amazon.nova-2-lite-v1:0 \
     > /private/path/bedrock-tool-turn.json
   ```

   The caller should use a synthetic stable prefix above the selected model's minimum, unchanged tool definitions and a harmless lookup followed by a second model request within the checkpoint TTL. Use the supported default five-minute checkpoint. If a prompt variant is needed for reliable tool execution, name and preserve the variant with the receipt, as for the existing Gemini and Cloudflare observations.
5. Record sanitized evidence: `authMode: "aws"`, region, model, exact commits and versions, packed artifact digest, configuration identity, UTC observation, request/attempt identities, checkpoint behavior, one tool execution and two logical requests. Keep credentials, raw private config and account identifiers outside tracked artifacts.
6. Require a positive, complete cache-read count on the second request and retain it in the same session's `/usage`. Session totals must agree with the observed attempt totals. Preserve missing, zero and positive read/write counts distinctly. A missing counter is an endpoint limitation only when supported by the observed transport; an error, a skipped run or a zero read is not passing cache evidence.
7. Retain failed observations and the conditions of any bounded rerun. After `coverage-evidence` has merged and the owner resumes Bedrock, use `start-slice` for `bedrock-validation`. Reconcile its exact-commit manifest, run its explicit Bedrock live check and repository checks, update the README and delivery record, and finish Claude review before its PR handoff. The earlier slice retains ownership of the nine-mode live evidence and paired outcome comparisons.

## Acceptance impact

Bedrock has its own `bedrock-live` criterion and blocked `bedrock-validation` slice. The current `coverage-evidence` slice can pass its explicitly scoped nine-mode live gate and outcome comparison checks. The default full live gate still requires Bedrock, and Phase 9 cannot be described as fully verified until this additional slice is verified. Existing successful provider observations keep their original commit and model pins.

## Review carry-forward

Claude approved the current source in [providers PR #23](https://github.com/esack7/propio-providers/pull/23#issuecomment-7265150363), with these non-blocking items to assess when preparing the Bedrock validation change:

- Bind validation to the expected producer commit, rather than relying only on agreement between records and the supplied manifest. The current operator handoff independently confirmed providers `b266f4056017880271d8213cb2947e686f8cf477` and agent `1504351337c453fb55ef4dd3735e5dd21a37ae5f`.
- Restrict unavailable-counter declarations to documented endpoint limitations. Ollama is the sole unavailable row in the current nine-mode evidence; all other rows have positive, complete second-request reads. The Bedrock-only gate already requires an observable hit.
- Update the README matrix for only the tested model/mode combinations, linking receipts at their original commit pins, and move the Phase 9/gateway sections before License. The current source README deliberately underclaims live verification while the frozen-candidate evidence lives in the meta repo.

The current immutable evidence and package failure/retry reports are in [coverage-evidence](../evidence/coverage-evidence/README.md). These review notes do not authorize resuming the deferred AWS probe.
