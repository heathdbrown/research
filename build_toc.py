"""Build and verify the repository Index in README.md."""

from __future__ import annotations

import argparse
import os
import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent
README_PATH = REPO_ROOT / "README.md"
ROOT_META_FILES = {"README.md", "AGENTS.md", "GLOSSARY.md", "CONTEXT.md", "CLAUDE.md", "GEMINI.md"}
ICM_META_FILES = {"AGENTS.md", "CLAUDE.md", "CONTEXT.md", "GEMINI.md", "_index.md"}
GENERIC_HEADINGS = {"overview", "resources", "references", "background", "links"}
LINK_RE = re.compile(r"\[[^\]]+\]\(([^)#]+\.md)\)")


def get_md_files(root: Path) -> list[Path]:
    """Return sorted relative paths to all content Markdown files."""
    files: list[Path] = []
    for path in root.rglob("*.md"):
        rel = path.relative_to(root)
        if any(part.startswith(".") or part.startswith("_") for part in rel.parts[:-1]):
            continue
        if len(rel.parts) == 1 and rel.name in ROOT_META_FILES:
            continue
        if rel.name in ICM_META_FILES:
            continue
        files.append(rel)
    return sorted(files, key=lambda p: tuple(part.lower() for part in p.parts))


def parse_metadata(file_path: Path) -> tuple[str | None, str | None]:
    """Extract (type, summary) from optional YAML frontmatter or fallback text."""
    text = file_path.read_text(encoding="utf-8-sig")
    lines = text.splitlines()

    fm_type: str | None = None
    fm_summary: str | None = None
    body_start = 0

    if lines and lines[0].strip() == "---":
        for idx in range(1, len(lines)):
            if lines[idx].strip() == "---":
                body_start = idx + 1
                break
            if ":" in lines[idx]:
                key, val = lines[idx].split(":", 1)
                key = key.strip().lower()
                val = val.strip().strip("\"'")
                if key == "type" and val:
                    fm_type = val
                elif key == "summary" and val:
                    fm_summary = val

    if fm_summary:
        return fm_type, fm_summary

    # Fallback: pick first clean prose line or non-generic heading
    in_code = False
    first_heading: str | None = None
    for raw in lines[body_start:]:
        line = raw.strip()
        if line.startswith("```") or line.startswith("'''"):
            in_code = not in_code
            continue
        if in_code or not line:
            continue
        if line.startswith("#"):
            heading = line.lstrip("#").strip()
            if (
                not first_heading
                and heading.lower() not in GENERIC_HEADINGS
                and not re.match(r"^\d{4}-\d{2}-\d{2}$", heading)
            ):
                first_heading = heading
            continue
        if (
            line.startswith(">")
            or line.startswith("|")
            or line.startswith("---")
            or line.startswith("<")
            or line.startswith("![")
            or line.startswith("- ")
            or line.startswith("* ")
            or line.startswith("http://")
            or line.startswith("https://")
        ):
            continue
        cleaned = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", line)
        cleaned = cleaned.replace("`", "").strip()
        if cleaned:
            if len(cleaned) > 100:
                cleaned = cleaned[:97].rstrip() + "..."
            return fm_type, cleaned

    if first_heading:
        return fm_type, first_heading
    return fm_type, None


def format_title(filename: str) -> str:
    """Turn a filename into a readable link title."""
    stem = Path(filename).stem
    if stem == "README":
        return "README"
    return stem.replace("_", " ").replace("-", " ").title()


def make_toc(md_files: list[Path], root: Path) -> dict:
    """Build a nested dict tree mapping folders and filenames to metadata."""
    toc_tree: dict = {}
    for rel in md_files:
        current = toc_tree
        for part in rel.parts[:-1]:
            current = current.setdefault(part, {})
        meta = parse_metadata(root / rel)
        current[rel.name] = (rel.as_posix(), meta[0], meta[1])
    return toc_tree


def render_toc(tree: dict, depth: int = 2) -> list[str]:
    """Render nested TOC lines using Markdown headings for directories."""
    lines: list[str] = []
    # Files at current level first, then subdirectories
    file_items = [(k, v) for k, v in tree.items() if not isinstance(v, dict)]
    dir_items = [(k, v) for k, v in tree.items() if isinstance(v, dict)]

    for filename, (rel_posix, note_type, summary) in file_items:
        title = format_title(filename)
        entry = f"- [{title}]({rel_posix})"
        if note_type:
            entry += f" *({note_type})*"
        if summary:
            entry += f" — {summary}"
        lines.append(entry)

    for dirname, subtree in dir_items:
        heading_prefix = "#" * min(depth, 6)
        heading_name = dirname.replace("-", " ").replace("_", " ").title()
        if lines and lines[-1] != "":
            lines.append("")
        lines.append(f"{heading_prefix} {heading_name}")
        lines.extend(render_toc(subtree, depth + 1))

    return lines


def generate_readme(root: Path) -> str:
    """Generate the full README.md content."""
    md_files = get_md_files(root)
    header = [
        "# Research Index",
        "",
        "Personal technical knowledge base. See [AGENTS.md](AGENTS.md) for filing rules and [GLOSSARY.md](GLOSSARY.md) for canonical terms.",
        "",
    ]
    body = render_toc(make_toc(md_files, root))
    return "\n".join(header + body).rstrip() + "\n"


def path_exists_case_sensitive(root: Path, rel_posix: str) -> bool:
    """Verify each path segment matches exact on-disk casing (even on Windows)."""
    current = root
    for part in rel_posix.split("/"):
        try:
            entries = os.listdir(current)
        except OSError:
            return False
        if part not in entries:
            return False
        current = current / part
    return current.is_file()


def check_readme(root: Path, expected: str) -> int:
    """Verify README.md matches generated output and all local links exist."""
    if not README_PATH.is_file():
        print("ERROR: README.md is missing.", file=sys.stderr)
        return 1

    actual = README_PATH.read_text(encoding="utf-8").replace("\r\n", "\n")
    if actual != expected:
        print("ERROR: README.md is out of date. Run `python build_toc.py`.", file=sys.stderr)
        return 1

    broken = [
        match
        for match in LINK_RE.findall(actual)
        if not path_exists_case_sensitive(root, match)
    ]
    if broken:
        print(f"ERROR: Broken or miscased links in README.md: {broken}", file=sys.stderr)
        return 1

    print("OK: README.md is up to date and all links resolve.")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Build or check README.md Index.")
    parser.add_argument(
        "--check",
        action="store_true",
        help="Exit non-zero if README.md is stale or has broken local links.",
    )
    args = parser.parse_args()

    expected = generate_readme(REPO_ROOT)
    if args.check:
        return check_readme(REPO_ROOT, expected)

    with open(README_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(expected)
    print(f"Updated {README_PATH.name} ({len(get_md_files(REPO_ROOT))} entries).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
