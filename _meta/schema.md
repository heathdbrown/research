# Research Schema

Rules for entries, Topic folders, and validation. Canonical terms live in [GLOSSARY.md](../GLOSSARY.md).

## Entry Types

Every content Markdown file under a Topic declares one canonical `type` in YAML frontmatter:

| `type` | Use for | Template |
|---|---|---|
| `note` | Curated technical reference, cheatsheet, or concept summary | [note.md](../_templates/note.md) |
| `runbook` | Procedural setup record or environment troubleshooting log | [runbook.md](../_templates/runbook.md) |
| `bookmark` | Curated list of external URLs (`links.md` or `overview.md`) | [bookmark.md](../_templates/bookmark.md) |
| `spec` | Architecture or requirements specification | [spec.md](../_templates/spec.md) |

## Frontmatter Contract

```yaml
---
type: note
summary: One-line description rendered in README.md.
tags: [optional, tags]
updated: YYYY-MM-DD
---
```

- `type` (required): one of `note`, `runbook`, `bookmark`, `spec`.
- `summary` (required): single concise line describing scope for [README.md](../README.md).
- `tags` (optional): lowercase keywords for filtering.
- `updated` (optional): ISO date `YYYY-MM-DD` of last substantive edit.

## Naming & Layout Rules

- **Topic folders**: lowercase `kebab-case` at the repository root (plus nested sub-topics such as `network/cisco/` when a Topic grows).
- **Entry filenames**: `kebab-case.md` using lowercase ASCII letters, digits, and hyphens. (`laws/README.md` is retained as a legacy filename to avoid breaking external links.)
- **Single-link rule**: fold standalone URLs into the Topic's `links.md` (`type: bookmark`) instead of creating one-line files.
- **Companion assets**: runnable scripts or code samples (e.g., `python/http-library-code-examples/`, `awx-in-docker/install.sh`) stay alongside their Topic entries and are not indexed as Markdown notes.
- **Topic contracts**: every Topic folder holds a `CONTEXT.md` (copied from [topic-CONTEXT.md](../_templates/topic-CONTEXT.md)).
- **One home per fact**: link across entries using relative Markdown paths rather than copying content.

## Automated Checks

1. `python build_toc.py --check` — ensures [README.md](../README.md) matches generated output and all indexed files exist with exact casing.
2. `python -I _tools/links.py` — ensures every relative Markdown link, `@` pointer, and `## Inputs` reference resolves.
