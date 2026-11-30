# Delivery plan

[delivery.json](delivery.json) owns status and commit-specific evidence. Repository: confirmed `propio-agent` only.

1. Reproduce the main-build credential-lock failure in Docker at the exact baseline; inspect isolated versus full-suite behavior and record the cause.
2. Implement the smallest demonstrated fix in slice `lock-serialization`, keeping real cross-process exclusion, cancellation and recovery assertions.
3. Run Linux Docker and native/structural checks, obtain independent review, and open one ready PR with before/after evidence.

Phase 10 remains closed. No merge, release or worktree close is authorized until the owner requests the next handoff.
