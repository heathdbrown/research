#!/usr/bin/env python3
"""Verify, commit, push, and close one intake issue.

Run from the repository root:
    python3.14 _intake/_tools/publish.py --issue 103 --topic tools/rex
    python3.14 _intake/_tools/publish.py --issue 103 --topic tools/rex --dry-run

The script refuses to publish unless `build_toc.py --check` and `_tools/links.py`
both pass. It stages only the named Topic paths plus README.md.
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / "_intake" / "raw"


def call(args: list[str], check: bool = False) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        args,
        cwd=ROOT,
        text=True,
        encoding="utf-8",
        errors="replace",
        capture_output=True,
        check=check,
    )


def say(proc: subprocess.CompletedProcess[str]) -> str:
    return (proc.stdout + proc.stderr).strip()


def validate_topic(value: str) -> str:
    path = (ROOT / value).resolve()
    try:
        rel = path.relative_to(ROOT)
    except ValueError:
        sys.exit(f"error: topic `{value}` is outside the repository")
    if not path.is_dir():
        sys.exit(f"error: topic folder `{rel.as_posix()}` does not exist")
    if rel.parts[0].startswith(("_", ".")):
        sys.exit(f"error: `{rel.as_posix()}` is workspace metadata, not a Topic")
    return rel.as_posix()


def run_checks(rebuild: bool) -> tuple[bool, list[str]]:
    steps: list[list[str]] = []
    if rebuild:
        steps.append([sys.executable, "build_toc.py"])
    steps.append([sys.executable, "build_toc.py", "--check"])
    steps.append([sys.executable, "-I", "_tools/links.py"])

    log: list[str] = []
    ok = True
    for step in steps:
        proc = call(step)
        log.append(f"$ {' '.join(step[1:])}\n{say(proc)}")
        if proc.returncode != 0:
            ok = False
            break
    return ok, log


def git(*args: str) -> subprocess.CompletedProcess[str]:
    return call(["git", *args])


def staged_any() -> bool:
    return git("diff", "--cached", "--quiet").returncode == 1


def files_from_log(number: int, topics: list[str]) -> list[str]:
    """Stage exactly the paths 03 recorded, never unrelated edits in the same Topic."""
    log = RAW / f"issue-{number}" / "file.md"
    if not log.is_file():
        return []
    kept: list[str] = []
    for raw in re.findall(r"`([^`]+)`", log.read_text(encoding="utf-8", errors="replace")):
        path = raw.replace("\\", "/").strip()
        if path != "README.md" and not any(path == t or path.startswith(f"{t}/") for t in topics):
            continue
        if (ROOT / path).exists():
            kept.append(path)
    return sorted(set(kept))


def write_log(number: int, lines: list[str], status: str) -> Path:
    run = RAW / f"issue-{number}"
    run.mkdir(parents=True, exist_ok=True)
    target = run / "publish.md"
    target.write_text("\n".join([f"# Publish - issue #{number}", "", f"- Status: {status}", ""] + lines) + "\n",
                      encoding="utf-8", newline="\n")
    return target


def main() -> int:
    parser = argparse.ArgumentParser(description="Publish filed research for one issue.")
    parser.add_argument("--issue", type=int, required=True, help="Issue number")
    parser.add_argument("--topic", action="append", required=True,
                        help="Topic folder touched by this run, relative to the repo root (repeatable)")
    parser.add_argument("--dry-run", action="store_true", help="Check and show, change nothing")
    parser.add_argument("--no-push", action="store_true", help="Commit locally, do not push or touch the issue")
    parser.add_argument("--no-close", action="store_true", help="Comment after pushing but leave the issue open")
    args = parser.parse_args()

    topics = sorted({validate_topic(t) for t in args.topic})
    checks_ok, check_log = run_checks(rebuild=not args.dry_run)

    if not checks_ok:
        print(check_log[-1])
        if not args.dry_run:
            path = write_log(args.issue, ["## Checks", "", *check_log], "fail: repository checks failed")
            print(f"failed; log -> {path.relative_to(ROOT).as_posix()}")
        return 1

    exact = files_from_log(args.issue, topics)
    stage_paths = exact or [*topics, "README.md"]
    stage_note = ("exact paths from file.md" if exact
                  else "whole Topic folders (no file.md entries found)")

    if args.dry_run:
        print(check_log[-1])
        print(f"would stage {stage_note}:")
        for path in stage_paths:
            print(f"  {path}")
        status = git("status", "--short", "--", *stage_paths)
        print(say(status) or "no changes in those paths")
        print("dry run: nothing staged, committed, pushed, or closed")
        return 0

    add = git("add", "--", *stage_paths)
    if add.returncode != 0:
        print(say(add))
        return 1
    if not staged_any():
        print("nothing to publish: Topic and README are already committed")
        write_log(args.issue, ["- Commit: none", "- Result: no diff to commit"], "pass: nothing to do")
        return 0

    message = f"add {' '.join(topics)} research from issue #{args.issue}"
    commit = git("commit", "-m", message)
    if commit.returncode != 0:
        print(say(commit))
        return 1
    sha = git("rev-parse", "--short", "HEAD").stdout.strip()
    files = [line for line in git("show", "--pretty=format:", "--name-only", "HEAD").stdout.splitlines() if line.strip()]

    log = ["## Checks", "", *check_log, "", "## Commit", "", f"- `{sha}` {message}", "", "## Files", ""]
    log += [f"- `{name}`" for name in files]
    log += ["", f"- Staging: {stage_note}"]

    if args.no_push:
        log += ["", f"- Pushed: no (`--no-push`)", f"- Issue: left open"]
        path = write_log(args.issue, log, "pass: committed locally")
        print(f"committed {sha}; not pushed. log -> {path.relative_to(ROOT).as_posix()}")
        return 0

    branch = git("rev-parse", "--abbrev-ref", "HEAD").stdout.strip()
    if branch in {"", "HEAD"}:
        sys.exit("error: detached HEAD; switch to a branch before publishing")

    push = git("push", "origin", branch)
    if push.returncode != 0:
        print(say(push))
        write_log(args.issue, log + ["", f"- Pushed: FAILED", say(push)], "fail: push failed")
        return 1

    repo = call(["gh", "repo", "view", "--json", "nameWithOwner", "-q", ".nameWithOwner"]).stdout.strip()
    url = f"https://github.com/{repo}/commit/{sha}" if repo else ""
    comment = f"Researched and filed in `{sha}`."
    if url:
        comment += f" {url}"
    if files:
        comment += "\n\n" + "\n".join(f"- `{name}`" for name in files)
    commented = call(["gh", "issue", "comment", str(args.issue), "--body", comment])

    closed = False
    if not args.no_close:
        closed = call(["gh", "issue", "close", str(args.issue), "--reason", "completed"]).returncode == 0

    log += ["", f"- Pushed: `origin/{branch}`", f"- Commit URL: {url or 'unknown'}",
            f"- Issue: {'closed' if closed else 'left open' if args.no_close else 'comment failed or close failed'}"]
    if commented.returncode != 0:
        log += ["", "## gh issue comment", "", say(commented)]
    path = write_log(args.issue, log, "pass: published")
    print(f"published {sha} to origin/{branch}; issue #{args.issue} "
          f"{'closed' if closed else 'left open'}. log -> {path.relative_to(ROOT).as_posix()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
