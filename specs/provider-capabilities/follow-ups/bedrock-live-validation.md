# Deferred Bedrock live validation

On 2026-11-29, the owner explicitly postponed Bedrock validation and requested a durable follow-up. Resume live calls when the owner asks to validate Bedrock later. Do not automatically retry probes or poll AWS while this work is deferred. The authoritative slice status is in [delivery.json](../delivery.json).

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

The setup session recorded successful SSO authentication, but Nova calls returned `ValidationException: Operation not allowed`. Applied Bedrock inference quotas were zero. The session records that the support case was submitted and was work in progress; its current resolution has not been independently checked. There is no passing Bedrock live receipt.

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
7. Retain failed observations and the conditions of any bounded rerun. Reconcile the final commit-pinned evidence manifest, run both live and evaluation gates, update the README and delivery record, and finish the factory's checks and Claude review before a final PR handoff.

## Acceptance impact

This is a scheduling deferral. It does not supply passing evidence, remove Bedrock from the required adapter set or waive the `live-cache` criterion. The strict live gate still requires Bedrock evidence, and Phase 9 cannot be described as fully verified while this requirement is pending. Existing successful provider observations keep their original commit and model pins.
