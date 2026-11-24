# What a second Propio consumer needed

A browser can drive a complete tool-using turn through the public Propio APIs. The spike used five named agent subpaths (agent-core, context, mcp, tools and policy), the public providers package and a real stdio echo child. It needed zero internal agent imports and zero agent patches. The server runs the Ollama adapter against a deterministic local HTTP endpoint. The experiment exercises provider requests and tool results without measuring model quality.

## Evidence

- Chromium submitted a message, displayed numbered protocol records, answered an approval and received the echo result. Denying a call and then approving the next gave a child invocation count of one.
- Two concurrent turns waited on separate approvals in one process. The wrong-session answer was rejected. Each session had its own echo process and counter. Closing the first session left the second able to complete its pending turn and submit another.
- A separate local probe on server commit `85e412d` observed the model endpoint's HTTP request bodies via Node's `http.server.request.start` diagnostics channel. Two clients each submitted two turns with distinct markers. All eight model requests retained the originating session's history and excluded the other session's markers.
- Independently inspecting the registry tarball for `@propio-ai/agent@1.4.0` showed that its agent-core JavaScript entry point exports only AgentRuntime. The example builds the public agent commit `333d016c765e5c8526fa2b5f10ae516fab77953d`. Its manifest still identifies the package as 1.1.4. Use the commit to reproduce the experiment.

All factory checks and the Ubuntu 24.04 clean-install CI job passed on reviewed commit `85e412d`. The first Linux job failed during Chromium installation because this Playwright version does not support Ubuntu 26.04. [Passing CI](https://github.com/esack7/propio-server/actions/runs/45327391077) · [Claude’s review](https://github.com/esack7/propio-server/pull/1#issuecomment-7122176210) · [Delivery evidence](delivery.json)

## Acceptance checks for follow-on phases

| Phase | Observed boundary | Check to carry forward |
| --- | --- | --- |
| 8 · Session stores | JSON event records support display and replay. Error stacks, message-level prompt plans and non-JSON values lose detail during normalization. The spike retained conversation state separately in memory. | Round-trip fixtures for errors, summarized prompts and substituted values. Restore conversational state separately and prove a continued turn retains its history. |
| 9 · Provider capabilities | The Ollama adapter reads OLLAMA_HOST and IS_SANDBOX even with an explicit endpoint. The spike temporarily masks and restores them during synchronous construction. | Construct two adapters with different explicit endpoints under conflicting ambient settings. Each reaches its configured endpoint without modifying the environment. |
| 12 · MCP maturity | The child uses inherited process defaults. The smoke test covers text. The adapter renders structured and media results into text for this path. | Exercise per-connection cwd and environment under conflicting parent defaults. Verify structured, image and binary results retain their promised fidelity or expose explicit loss metadata. |
| 14 · Primitive packages | The published release lacks the session API. Building the pinned agent also builds its CLI. The server currently resolves providers, the MCP SDK and Zod through hoisted dependencies. | Package and version all required public entry points. A clean consumer with declared direct dependencies and a strict install must pass the browser test without building the producer. |
| 15 · Chat server | The page streams live events from an in-memory log. The spike did not exercise automatic reconnect, slow clients, retention, authentication or durable recovery. | Reattach during a pending approval with a validated cursor and bounded replay. Exercise slow-client handling and expiry while a second session remains active. |

The [server findings](https://github.com/esack7/propio-server/blob/85e412d66b99d5324bdce85e793333de66fdcabe/findings.md) give the implementation references and distinguish code inspection from behaviors exercised by the tests.
