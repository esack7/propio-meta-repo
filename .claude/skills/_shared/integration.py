"""Create and validate spec integration refs without changing reference worktrees."""

from copy import deepcopy
import json

from delivery import atomic_json, git, is_ancestor, run


def check_tip(d, repo, head, data=None):
    data = d.load() if data is None else data
    receipt = data["integration"]["repositories"][repo]
    ref, _ = d.paths(repo)
    if not is_ancestor(ref, receipt["base_commit"], head):
        raise ValueError(f"{repo}: spec branch diverged from its recorded starting commit")
    allowed = {receipt["base_commit"]}
    for s in data["slices"]:
        if s["repo"] == repo and s.get("pr"):
            state = json.loads(run("gh", "pr", "view", s["pr"], "--repo", d.repos[repo]["url"], "--json", "state"))
            if state["state"] != "MERGED":
                continue  # An open PR's advanced head still needs the runner's fresh review.
            p = d.pr_state(s)
            if p["state"] == "MERGED" and p.get("mergeCommit"):
                allowed.add(p["mergeCommit"]["oid"])
    if head not in allowed:
        raise ValueError(f"{repo}: spec branch has an unrecorded head; inspect it before continuing")


def prepare(d):
    data = d.load()
    branch = f"spec/{d.spec}/main"
    repos = sorted({s["repo"] for s in data["slices"]})
    if not repos or not data["working_agreement"].strip():
        raise ValueError("populate the slice plan and working agreement before preparing spec integration")
    if not data.get("integration") and any(s.get("branch") or s.get("pr") for s in data["slices"]):
        raise ValueError("this spec already started against the default branch; explicit migration is required before factory complete")
    remote_ref = "refs/heads/" + branch
    observed, bases = {}, {}
    # Validate every repository before recording intent or creating a remote ref.
    for repo in repos:
        ref, _ = d.paths(repo)
        if branch == d.repos[repo]["default"]:
            raise ValueError("spec branch collides with the configured default branch")
        if git(ref, "remote", "get-url", "--push", "--all", "origin").splitlines() != [d.repos[repo]["url"]]:
            raise ValueError(f"{repo}: origin push destination differs from the selected repository")
        default = d.repos[repo]["default"]
        git(ref, "fetch", "--no-tags", "origin", f"+refs/heads/{default}:refs/remotes/origin/{default}")
        bases[repo] = git(ref, "rev-parse", "refs/remotes/origin/" + default)
        remote = git(ref, "ls-remote", "--heads", "origin", remote_ref)
        observed[repo] = remote.split()[0] if remote else None
        if not data.get("integration") and remote:
            raise ValueError(f"{repo}: remote spec branch already exists without an ownership record; refusing to adopt it")
    if not data.get("integration"):
        updated = deepcopy(data)
        updated["integration"] = dict(branch=branch, repositories={r: dict(base_commit=bases[r]) for r in repos})
        d.validate(updated)
        atomic_json(d.path, updated)
        data = updated
    for repo in repos:
        ref, _ = d.paths(repo)
        receipt = data["integration"]["repositories"][repo]
        if observed[repo] is None:
            if receipt.get("pr"):
                d.confirm_integration(repo, data)
                continue  # GitHub may delete the final PR's source branch after human merge.
            if any(s["repo"] == repo and s.get("branch") for s in data["slices"]):
                raise ValueError(f"{repo}: active spec branch disappeared; refusing to recreate it")
            # Persisted intent plus a create-only lease makes interrupted creation retryable.
            git(ref, "push", "--no-follow-tags", "--recurse-submodules=no",
                f"--force-with-lease={remote_ref}:", "origin", f"{receipt['base_commit']}:{remote_ref}")
        git(ref, "fetch", "--no-tags", "origin", f"+{remote_ref}:refs/remotes/origin/{branch}")
        check_tip(d, repo, git(ref, "rev-parse", "refs/remotes/origin/" + branch), data)
        print(f"Spec branch ready: {repo}/{branch}", flush=True)
