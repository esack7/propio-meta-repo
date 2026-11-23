# Delivering outcome evaluations

[Delivery record](delivery.json) tracks branches, approvals, checks and merge evidence. [Requirements](requirements.md) defines acceptance. The slices build on each other in this order.

1. **coding-fixtures** — Define both coding tasks and grade untouched, correct, partial and tampered workspaces.
2. **cli-runner** — Run those fixtures through the actual non-interactive CLI with a scripted provider, controlled trial state, timeouts and explicit provider selection.
3. **safety-fixtures** — Add the two defensive cases and demonstrate that the permission grader catches a permitted side effect.
4. **trial-reports** — Aggregate repeated trials, attach trace measurements, compare configurations and document the operator workflow.

Use the factory checks in the delivery record at each handoff. A scripted run validates the harness. Model-quality evidence comes from explicitly selected model configurations.
