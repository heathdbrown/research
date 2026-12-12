# agile - craft, agile practice, and software-learning notes

One job: hold `agile` entries (`note`, `runbook`, `bookmark`, `spec`) drawn from interviews, talks, and books on software craft.

## Inputs
- Reference: `../GLOSSARY.md`
- Reference: `../_meta/schema.md`
- Reference: `../_templates/`

Do NOT load: unrelated Topic folders unless cross-linking a specific entry.

## Process
1. Check [README.md](../README.md) for an existing entry before adding a new file.
2. Copy the matching template from `../_templates/` to `<kebab-case>.md`, or fold standalone URLs into `links.md` (`type: bookmark`).
3. For interview and talk notes, keep quotes verbatim, cite them by timestamp, and leave the raw transcript beside the entry as a companion asset.
4. Keep relative links valid and cite primary-source URLs.

## Outputs
- `<kebab-case>.md` — classified `agile` entry with YAML frontmatter
- `<source>-transcript.txt` — verbatim companion asset, not indexed as a note

## Check
Run `python build_toc.py && python build_toc.py --check` and `python -I _tools/links.py` from the workspace root; both must exit `0`.
