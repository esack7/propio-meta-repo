# Integrated consumer evidence

[Passing Ubuntu CI run](https://github.com/esack7/propio-agent/actions/runs/46849007687) for [PR 172](https://github.com/esack7/propio-agent/pull/172), source head `37eb62de6305eb1f048dafafa5cbf1b24d798bc7`.

Both Node 22 and Node 24.10.0 jobs passed all five criteria on Ubuntu 24.04 with npm 10.9.9. Browser receipts identify Playwright Core 1.51.1, Chromium revision 1161 and the actual browser version. Ordinary and linked production installs passed, including real remote-result answers, denial/approval invocation counts, event ordering, isolated histories and continued operation after the other owner closes. Boundary acceptance is retained in the successful job metadata; the other four criteria have individual receipts and per-layout production locks here.

`run.json` records the reviewed source head. Receipt `reviewedRevision` fields identify GitHub's tested PR merge snapshot, which differs from the source head. `verification.json` distinguishes these identities and records validation of all nine candidate tarballs per Node matrix against every receipt's integrity and shasum. Supplemental optional-package constraints come from exact locked manifests after byte-integrity and name/version checks; the npm10 locks themselves omit libc.

The downloaded tarballs remain locally under the ignored `.factory-runs/consumer-install/accepted-ci-46849007687/` directory. GitHub artifact IDs and ZIP digests are recorded in `artifacts.json`. This evidence proves candidate installs and behavior; it does not certify npm publication or independent production adoption. Historical accepted custom-client evidence remains in `../mcp-custom-fc70f0c/`.

The [final required CI run](https://github.com/esack7/propio-agent/actions/runs/46850874754) passed on attempt 2 after a toolchain-download timeout. No source change or skipped assertion was needed. PR 172 merged as `df135a6305c2188662274fb72fb8c493de1eda10`; `final-gate.json` records the passing jobs and exact source/merge identities.
