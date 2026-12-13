#!/usr/bin/env python3
"""Capture one GitHub Issue verbatim into the intake run folder.

Run from the repository root:
    python3.14 _intake/_tools/issue.py 103
    python3.14 _intake/_tools/issue.py --list

Writes `_intake/raw/issue-<n>/issue.md` and prints its path. Standard library plus
the authenticated `gh` CLI.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

REPO = "heathdbrown/research"
ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / "_intake" / "raw"


def gh(*args: str) -> str:
    try:
        out = subprocess.run(
            ["gh", *args],
            cwd=ROOT,
            check=True,
            capture_output=True,
            text=True,
            encoding="utf-8",
        )
    except FileNotFoundError:
        sys.exit("error: `gh` is not installed. Install GitHub CLI and run `gh auth login`.")
    except subprocess.CalledProcessError as exc:
        detail = (exc.stderr or exc.stdout or "").strip()
        sys.exit(f"error: gh {' '.join(args)} failed\n{detail}")
    return out.stdout


def list_open() -> int:
    issues = json.loads(
        gh("issue", "list", "--repo", REPO, "--state", "open", "--limit", "200",
           "--json", "number,title")
    )
    if not issues:
        print("No open issues.")
        return 0
    for issue in reversed(issues):
        print(f"#{issue['number']:>4}  {issue['title']}")
    return 0


def capture(number: int) -> int:
    data = json.loads(
        gh("issue", "view", str(number), "--repo", REPO,
           "--json", "number,title,body,url,state,labels,createdAt")
    )
    labels = ", ".join(label["name"] for label in data.get("labels", [])) or "(none)"
    body = (data.get("body") or "").strip() or "(empty)"
    text = (
        f"# Issue #{data['number']} - {data['title']}\n"
        f"\n"
        f"- URL: {data['url']}\n"
        f"- State: {data['state']}\n"
        f"- Labels: {labels}\n"
        f"- Created: {data['createdAt']}\n"
        f"\n"
        f"## Title\n"
        f"\n"
        f"{data['title']}\n"
        f"\n"
        f"## Body\n"
        f"\n"
        f"{body}\n"
    )
    run = RAW / f"issue-{number}"
    run.mkdir(parents=True, exist_ok=True)
    target = run / "issue.md"
    target.write_text(text, encoding="utf-8", newline="\n")
    print(target.relative_to(ROOT).as_posix())
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Capture a GitHub issue into the intake run folder.")
    parser.add_argument("number", nargs="?", type=int, help="Issue number to capture")
    parser.add_argument("--list", action="store_true", help="List open issue numbers and titles")
    args = parser.parse_args()

    if args.list:
        return list_open()
    if args.number is None:
        parser.error("give an issue number or --list")
    return capture(args.number)


if __name__ == "__main__":
    raise SystemExit(main())
