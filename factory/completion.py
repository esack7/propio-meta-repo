"""Finalize a reviewed PR and request integration at its exact head."""

import json
import re
import time
from datetime import datetime, timezone
from urllib.parse import urlsplit

from agents import FactoryError
from delivery import git, run
from drafts import draft_description, lookup, neutralize_markdown, pending_checks, verify_pr

PR_STATE = """query($id: ID!) {
  node(id: $id) { ... on PullRequest {
    number url state isDraft isCrossRepository headRefName headRefOid baseRefName body
    lastEditedAt reviewDecision mergeStateStatus isInMergeQueue isMergeQueueEnabled
    repository { nameWithOwner squashMergeAllowed mergeCommitAllowed rebaseMergeAllowed }
  } }
}"""
MERGE = """mutation($id: ID!, $head: GitObjectID!, $method: PullRequestMergeMethod!) {
  mergePullRequest(input: {pullRequestId: $id, expectedHeadOid: $head, mergeMethod: $method}) {
    pullRequest { state }
  }
}"""
ENQUEUE = """mutation($id: ID!, $head: GitObjectID!) {
  enqueuePullRequest(input: {pullRequestId: $id, expectedHeadOid: $head}) { mergeQueueEntry { id } }
}"""
REVIEW_LINE = re.compile(r"^Reviewed commit:[^\n]*$", re.MULTILINE)


def graphql(host, query, **variables):
    args = ["gh", "api", "graphql", "--hostname", host, "-f", "query=" + query]
    for key, value in variables.items():
        args.extend(["-f", f"{key}={value}"])
    result = json.loads(run(*args))
    if result.get("errors"):
        raise FactoryError(str(result["errors"]))
    return result["data"]


def reviewed_description(s, criteria, head, rationale):
    evidence = "\n".join(f"- {criteria[c]}\n  {s['evidence'][c]['check']}" for c in s["criteria"])
    return (f"## Summary\n\n{neutralize_markdown(rationale)}\n\n## Verification\n\n{evidence}\n\n"
            f"Reviewed commit: `{head}`")


def final_body(pr, spec, s, criteria, head, rationale, comment, previous):
    line = f"Reviewed commit: `{head}`"
    body = pr["body"].rstrip()
    reviewed = reviewed_description(s, criteria, head, rationale)
    if body == reviewed:
        return body
    if previous and body == previous:
        body = reviewed
    lines = REVIEW_LINE.findall(body)
    if len(lines) > 1:
        raise FactoryError(f"{pr['url']}: consolidate the duplicate Reviewed commit lines")
    body = REVIEW_LINE.sub(line, body) if lines else body + "\n\n" + line
    if body == draft_description(spec, s, head, criteria):
        body = reviewed
    if comment not in body:
        body += f"\n\n[Automated review]({comment}) · [CI checks]({pr['url']}/checks)"
    return body.strip()


def workflow_runs(host, pr, head, workflows):
    if not workflows:
        return {}
    path = f"repos/{pr['repository']['nameWithOwner']}/actions/runs"
    result = json.loads(run("gh", "api", "--hostname", host, "--method", "GET", path,
                            "-f", "event=pull_request", "-f", "head_sha=" + head,
                            "-f", "branch=" + pr["headRefName"], "-f", "per_page=100"))
    latest = {}
    for row in result["workflow_runs"]:
        if (row["name"] in workflows and row["head_sha"] == head and row["event"] == "pull_request"
                and any(p["number"] == pr["number"] for p in row["pull_requests"])):
            name = row["name"]
            if name not in latest or row["id"] > latest[name]["id"]:
                latest[name] = row
    return latest


def check_workflows(target, pr, gates, runs, edit):
    pending = []
    jobs_by_run = {}
    for gate in gates:
        workflow, job = gate.split(" / ", 1)
        row = runs.get(workflow)
        if (not row or row["created_at"] < (pr["lastEditedAt"] or "")
                or (edit and (row["id"] <= edit["previous"].get(workflow, 0)
                              or row["created_at"] < edit["started"]))):
            pending.append(gate)
            continue
        if row["status"] != "completed":
            pending.append(gate)
            continue
        if row["conclusion"] != "success":
            raise FactoryError(f"{gate}: {row['conclusion']} on {row['html_url']}")
        if row["id"] not in jobs_by_run:
            jobs_by_run[row["id"]] = json.loads(run("gh", "run", "view", row["id"], "--repo", target,
                                                    "--json", "jobs"))["jobs"]
        matches = [j for j in jobs_by_run[row["id"]] if j["name"] == job]
        if len(matches) != 1 or matches[0]["conclusion"] != "success":
            raise FactoryError(f"{gate}: missing or unsuccessful job on {row['html_url']}")
    return pending


def wait_for(deadline, url, reason):
    remaining = deadline - time.monotonic()
    if remaining <= 0:
        raise FactoryError(f"{url}: still waiting for {reason}. Rerun factory complete to continue.")
    print(f"Waiting for {reason} on {url}", flush=True)
    time.sleep(min(10, remaining))


def post_merge_workflows(config, slices):
    configured = config.get("post_merge_workflows", {})
    workflows = {}
    for repo in sorted({s["repo"] for s in slices}):
        gate = configured.get(repo) if isinstance(configured, dict) else None
        if (not isinstance(gate, dict) or not isinstance(gate.get("workflow"), str)
                or not gate["workflow"].strip() or gate.get("event") not in {"push", "workflow_dispatch"}):
            raise FactoryError(f"configure post_merge_workflows for {repo} with a workflow and a default-branch event")
        workflows[repo] = gate
    return workflows


def verify_main_builds(d, workflows, timeout):
    if type(timeout) is not int or timeout <= 0:
        raise FactoryError("timeout_seconds must be a positive integer")
    evidence = {}
    for repo, gate in workflows.items():
        target = d.repos[repo]["url"]
        base = d.repos[repo]["default"]
        ref, _ = d.paths(repo)
        # reconcile has freshly fetched this ref and proved every integration is reachable.
        head = git(ref, "rev-parse", "refs/remotes/origin/" + base)
        workflow, event = gate["workflow"], gate["event"]
        label = f"{repo} {base}@{head} ({workflow})"
        deadline = time.monotonic() + timeout
        while True:
            rows = json.loads(run("gh", "run", "list", "--repo", target, "--workflow", workflow,
                                  "--event", event, "--branch", base, "--commit", head, "--limit", "1",
                                  "--json", "databaseId,attempt,headSha,headBranch,event,status,conclusion,url"))
            row = next((r for r in rows if r["headSha"] == head and r["headBranch"] == base
                        and r["event"] == event), None)
            if row and row["status"] == "completed":
                if row["conclusion"] != "success":
                    raise FactoryError(f"{label}: post-merge CI finished with {row['conclusion']}: {row['url']}. "
                                       "Resolve the failure and rerun factory complete.")
                evidence[repo] = dict(row, workflow=workflow)
                print(f"Post-merge CI passed: {label} {row['url']}", flush=True)
                break
            reason = f"{event} run on {label}"
            if event == "workflow_dispatch" and not row:
                raise FactoryError(f"Run {workflow} on {repo}/{base} at {head}, then rerun factory complete.")
            wait_for(deadline, row["url"] if row else target, reason)
    return evidence


def merge_reviewed(d, j, s, reference, rationale, validate):
    st = j.state
    head = st["head"]
    target = d.repos[s["repo"]]["url"]
    base = d.repos[s["repo"]]["default"]
    host = urlsplit(reference["url"]).hostname
    node = reference["id"]
    workflow_gates = [g for g in st["ready_checks"] if " / " in g]
    workflows = {g.split(" / ", 1)[0] for g in workflow_gates}
    standalone = [g for g in st["ready_checks"] if g not in workflow_gates]
    deadline = time.monotonic() + st["ci_timeout"]
    submitted = False
    saw_queue = False
    while True:
        pr = graphql(host, PR_STATE, id=node)["node"]
        if pr["state"] == "MERGED":
            return  # reconcile independently proves the merged head, base and integration commit
        verify_pr(pr, s, base, draft=False)
        if pr["headRefOid"] != head:
            return  # The scheduler will fetch and review the new head before merging.
        if pr["reviewDecision"] in {"CHANGES_REQUESTED", "REVIEW_REQUIRED"}:
            raise FactoryError(f"{pr['url']}: {pr['reviewDecision']}; resolve the required review and rerun complete")
        if pr["isInMergeQueue"]:
            saw_queue = True
            wait_for(deadline, pr["url"], "the merge queue")
            continue
        if saw_queue:
            raise FactoryError(f"{pr['url']}: merge request is no longer queued and the PR is open; inspect GitHub")
        if submitted:
            wait_for(deadline, pr["url"], "GitHub to confirm the merge request")
            continue
        runs = workflow_runs(host, pr, head, workflows)
        body = final_body(pr, d.spec, s, st["expected"]["criteria"], head, rationale,
                          st["review_comment_url"], st.get("previous_description"))
        edit = j.state.get("completion_edit")
        if pr["body"].strip() != body:
            validate()
            if graphql(host, PR_STATE, id=node)["node"] != pr:
                wait_for(deadline, pr["url"], "a stable PR description")
                continue
            edit = {"previous": {name: row["id"] for name, row in runs.items()},
                    "started": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")}
            j.save("ready", completion_edit=edit)
            run("gh", "pr", "edit", s["pr"], "--repo", target, "--body-file", "-", input_text=body)
            continue
        pending = check_workflows(target, pr, workflow_gates, runs, edit)
        if standalone:
            checks = lookup(target, s, checks=True)
            verify_pr(checks, s, base, head, draft=False)
            # At this boundary contradictory reports cannot authorize a merge.
            for check in checks["statusCheckRollup"]:
                name = check.get("context") or check.get("name")
                if name in standalone and not check.get("workflowName"):
                    pending.extend(pending_checks(dict(checks, statusCheckRollup=[check]), [name]))
            pending.extend(pending_checks(checks, standalone))
        if pending or pr["mergeStateStatus"] == "UNKNOWN":
            wait_for(deadline, pr["url"], ", ".join(pending) or "GitHub mergeability")
            continue
        queue = pr["isMergeQueueEnabled"]
        if pr["mergeStateStatus"] not in ({"CLEAN", "HAS_HOOKS", "BLOCKED"} if queue else {"CLEAN", "HAS_HOOKS"}):
            raise FactoryError(f"{pr['url']}: merge state {pr['mergeStateStatus']}; resolve the repository requirement")
        validate()
        # CI lookups can take time. Recheck the description, base, queue and review decision.
        if graphql(host, PR_STATE, id=node)["node"] != pr:
            wait_for(deadline, pr["url"], "a stable PR")
            continue
        try:
            if queue:
                graphql(host, ENQUEUE, id=node, head=head)
            else:
                repository = pr["repository"]
                methods = (("squashMergeAllowed", "SQUASH"), ("mergeCommitAllowed", "MERGE"),
                           ("rebaseMergeAllowed", "REBASE"))
                method = next((method for field, method in methods if repository[field]), None)
                if not method:
                    raise FactoryError(f"{pr['url']}: no merge method available")
                graphql(host, MERGE, id=node, head=head, method=method)
        except ValueError as exc:
            # GitHub may have committed the mutation before the response was lost.
            observed = graphql(host, PR_STATE, id=node)["node"]
            if observed["state"] == "MERGED" or observed["headRefOid"] != head:
                return
            if not observed["isInMergeQueue"]:
                raise FactoryError(f"{pr['url']}: GitHub refused or could not confirm the merge: {exc}") from exc
        submitted = True
