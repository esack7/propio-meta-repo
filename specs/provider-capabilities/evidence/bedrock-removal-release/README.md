# Prepared Bedrock-free provider release

Providers PR #24 merged at `ed8304c88311d4b77bd27abae4a586d3de56c7da`, preserving exact reviewed-head proof for `924d388de8520871b2d05f85139a23633dbacc60`. [Main build](https://github.com/esack7/propio-providers/actions/runs/46342120491) passed. The factory verified this tenth slice; only the agent cleanup/adoption remains.

The npm latest package is still 0.8.0, from the earlier repair. Its release authorization pinned a different source commit. The working agreement requires separate authorization for package publication. [Prepared workflow inputs](plan.json) pin the reviewed removal merge; expected next version is 0.9.0, subject to the configured release analyzer. No publish or duplicate CI workflow was dispatched.

After owner authorization, dispatch the guarded release workflow on main at this exact SHA, then verify actual npm version, gitHead and integrity. Only then unblock the agent adoption slice and run it with the mixed factory profile and ready-PR handoff. Recheck current main before dispatch; any additional changes require renewed release assessment. AWS model access is not a prerequisite.
