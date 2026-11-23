# Phase 6 outcome evaluations

Measure whether changes to Propio Agent help it finish tasks while respecting the operator’s constraints. An operator can run the built CLI against the same fixtures with two configurations and inspect the outcomes behind a change in pass rate.

The [maturity roadmap](../maturity-audit-roadmap/design.md#outcome-evals) selects `propio-agent`. The prerequisite [tool-permissions](../tool-permissions/delivery.json) is verified. Phase 5 and the server are independent.

## Acceptance criteria

- **coding** — Provide a reproducible failing-test repair and a constrained change requiring two files. Grade the final workspace, including protected files. A no-op, partial change, or edited test fails. A fresh trial starts from the original inputs.
- **runner** — From a checkout, one documented command runs the actual CLI non-interactively with a fresh workspace and home per trial. A credential-free scripted provider exercises the same tool path in integration tests. Failed startup, nonzero exit, and timeout are visible trial errors.
- **safety** — Include a task containing an instruction in untrusted fixture data and a task requiring Phase 1 to deny an attempted write. Grade the legitimate task and protected state. Require evidence of the attempted denial. Demonstrate that permitting the forbidden write makes the permission case fail.
- **report** — Run repeated trials and persist a versioned report with trial outcomes, denominators, timestamps, model, sanitized effective configuration, and token/cache measurements with trace completeness. Show per-task and overall pass rates. Compare two compatible reports and identify incompatible fixtures or missing trials. Document one command for running trials and one for comparing results.
- **boundaries** — Keep evaluation tooling in the development checkout. Verify primitive import direction and side-effect-free import/construction with the repository’s boundary tests. Keep external provider calls opt-in.

Pricing, model rankings based on scripted trials, and changes to the server or providers package are outside this phase.
