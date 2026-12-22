#!/usr/bin/env python3
"""Canonical workspace check: run all repo invariants in sequence.

Single definition of "how to check this repo".
Invoked as: uv run python scripts/check.py
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

CHECKS = [
    {
        "name": "README index (build_toc.py --check)",
        "cmd": [sys.executable, str(ROOT / "build_toc.py"), "--check"],
    },
    {
        "name": "ICM links and inputs (_tools/links.py)",
        "cmd": [sys.executable, "-I", str(ROOT / "_tools" / "links.py")],
    },
]


def main() -> int:
    failed: list[str] = []
    for check in CHECKS:
        name = check["name"]
        print(f"==> {name}")
        result = subprocess.run(check["cmd"], cwd=ROOT)
        if result.returncode != 0:
            print(f"FAIL: {name} (exit {result.returncode})")
            failed.append(name)
        else:
            print(f"PASS: {name}")
        print()

    if failed:
        print(f"Workspace check FAILED ({len(failed)}/{len(CHECKS)}):")
        for name in failed:
            print(f"  - {name}")
        return 1

    print(f"Workspace check PASSED ({len(CHECKS)}/{len(CHECKS)}).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
