# Delivering remote MCP

Each slice is one Propio Agent PR. The [delivery record](delivery.json) owns dependencies, status, factory checks and commit-specific evidence. The [requirements](requirements.md) define what those checks must demonstrate.

1. **http-transport** — Add the remote config variant, SDK transport and transport-specific cleanup. Exercise discovery and calls with HTTP and stdio configured together. Cover enable/disable persistence, timeout and reconnect.
2. **scoped-oauth** — Bind the primitive to its owner, add the injected credential contract and SDK OAuth adapter, and exercise two isolated managers with a shared in-memory store and one protected endpoint.
3. **cli-login** — Supply durable CLI storage, login/logout, callback handling and actionable status. Demonstrate login, restart, refresh and sign-out with the actual CLI integration and temporary homes. Document configuration and commands.
4. **tool-controls** — Implement per-server filters and verify Phase 1 policy at dispatch. Demonstrate discovery, approval, denial and stale-handle behavior against counted fixture calls. Run the combined remote and stdio regressions and document the policy example.
