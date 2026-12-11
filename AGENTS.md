# Research Repository

Read [README.md](README.md) (the **Index**) and [GLOSSARY.md](GLOSSARY.md) before browsing or adding entries.

## Reading

1. Scan `README.md` first to locate matching entries by **Topic**, type, and summary.
2. Open only the specific files relevant to the current task.

## Filing New Entries

1. Pick the existing **Topic** folder that fits best. Create a new lowercase `kebab-case` folder only when no existing Topic fits.
2. Name the file `kebab-case.md` using lowercase ASCII letters, digits, and hyphens.
3. Classify the entry using a canonical type from `GLOSSARY.md` (`note`, `runbook`, `bookmark`, or `spec`) and start the file with YAML frontmatter:

```yaml
---
type: note
summary: One-line description for README.md.
tags: [optional, tags]
updated: YYYY-MM-DD
---
```

4. Cite primary-source URLs for factual claims. Fold single-link URLs into the Topic's `links.md` (`type: bookmark`) instead of creating one-line files.
5. Regenerate and verify the Index after any file addition, rename, or frontmatter update:

```bash
python build_toc.py && python build_toc.py --check
```
