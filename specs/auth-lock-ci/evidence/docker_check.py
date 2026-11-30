"""Test exact tracked source in disposable Linux containers without host secrets."""

import argparse
import hashlib
import json
import pathlib
import shutil
import signal
import subprocess
import tempfile
import uuid


def command(*args, **kwargs):
    return subprocess.check_output(args, text=True, **kwargs).strip()


def interrupted(signum, _frame):
    raise SystemExit(128 + signum)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--baseline", action="store_true")
    args = parser.parse_args()
    evidence = pathlib.Path(__file__).resolve().parent
    spec = evidence.parent
    worktree = pathlib.Path.cwd().resolve()
    if worktree != (spec / "repos/propio-agent").resolve():
        raise SystemExit("Run from the registered auth-lock-ci propio-agent worktree")
    if command("git", "status", "--porcelain", cwd=worktree):
        raise SystemExit("Docker evidence requires a clean signed candidate")
    sha = command("git", "rev-parse", "HEAD", cwd=worktree)
    mode = "baseline" if args.baseline else "candidate"
    staging = spec / ".factory-runs/docker"
    staging.mkdir(parents=True, exist_ok=True)
    case = pathlib.Path(tempfile.mkdtemp(prefix=mode + "-", dir=staging))
    inputs = case / "input"
    inputs.mkdir()
    subprocess.run(["git", "archive", "--format=tar", "-o", str(inputs / "source.tar"), sha], cwd=worktree, check=True)
    for name in ("run-linux.sh", "gc-probe.mjs"):
        shutil.copy2(evidence / name, inputs / name)
    image = "node:24.10.0-bookworm"
    receipts = []
    for arch in ("amd64", "arm64"):
        destination = evidence / f"linux-{mode}-{sha[:8]}-{arch}"
        destination.mkdir(exist_ok=True)
        name = "propio-auth-lock-" + uuid.uuid4().hex[:10]
        container = None
        try:
            container = command(
                "docker", "run", "-d", "--name", name, "--platform", "linux/" + arch,
                "--init", "--user", "node", "--env", "HOME=/home/node", "--env", "CI=true",
                "--env", "REPRO_COMMIT=" + sha, "--env", "RUN_FULL=" + ("1" if arch == "arm64" else "0"),
                "--mount", f"type=bind,source={inputs},target=/input,readonly",
                image, "bash", "/input/run-linux.sh",
            )
            print(f"Docker {mode} {sha[:8]} linux/{arch}: {container[:12]}", flush=True)
            command("docker", "wait", container, timeout=1100)
            state = json.loads(command("docker", "inspect", container))[0]
            (destination / "container-state.json").write_text(json.dumps({"image": state["Image"], "state": state["State"]}, indent=2) + "\n")
            with (destination / "container.log").open("w") as output:
                subprocess.run(["docker", "logs", container], stdout=output, stderr=subprocess.STDOUT, check=True)
            if state["State"]["ExitCode"] != 0 or state["State"]["OOMKilled"]:
                raise RuntimeError(f"Linux {arch} setup/resource failure; see {destination}")
            names = ["result.json", "runtime.json", "focused.log", "gc-probe.log", "install.log", "build.log"]
            if arch == "arm64":
                names.append("full.log")
            for filename in names:
                subprocess.run(["docker", "cp", container + ":/tmp/auth-lock-work/" + filename, str(destination / filename)], check=True)
            result = json.loads((destination / "result.json").read_text())
            result["gcProbe"] = json.loads((destination / "gc-probe.log").read_text())
            expected_arch = "x64" if arch == "amd64" else "arm64"
            assert result["runtime"]["source"] == sha and result["runtime"]["arch"] == expected_arch
            receipts.append({"directory": str(destination.relative_to(evidence)), **result})
            print(f"linux/{arch}: focused={result['focusedExit']} gc={result['gcExit']} full={result['fullExit']}", flush=True)
        finally:
            if container:
                subprocess.run(["docker", "rm", "-f", container], stdout=subprocess.DEVNULL, check=False)
    receipt = {"source": sha, "image": image, "mode": mode, "lockSha256": hashlib.sha256((worktree / "npm-shrinkwrap.json").read_bytes()).hexdigest(), "receipts": receipts}
    (evidence / f"docker-{mode}-{sha[:8]}.json").write_text(json.dumps(receipt, indent=2) + "\n")
    if args.baseline:
        if not all(r["gcExit"] != 0 and r["gcProbe"]["ownerAliveBeforeContender"] and r["gcProbe"]["ownerAliveAfterContender"] and r["gcProbe"]["contenderRan"] and "garbage collection" in r["gcProbe"]["stderr"] for r in receipts):
            raise SystemExit("Baseline did not reproduce forced-GC exclusion failure on both architectures")
    elif not all(r["focusedExit"] == r["gcExit"] == 0 and (r["fullExit"] == 0 or r["runtime"]["arch"] == "x64") for r in receipts):
        raise SystemExit("Linux candidate verification failed; inspect receipts")


if __name__ == "__main__":
    signal.signal(signal.SIGTERM, interrupted)
    main()
