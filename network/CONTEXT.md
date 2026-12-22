# network - Networking protocols, lab topologies, gear, and vendor sub-topics

One job: hold `network` entries (`note`, `runbook`, `bookmark`, `spec`).

## Inputs
- Reference: `../GLOSSARY.md`
- Reference: `../_meta/schema.md`
- Reference: `../_templates/`

Do NOT load: unrelated Topic folders unless cross-linking a specific entry.

## Structure Notes
- Sub-topic: [autocon-6/CONTEXT.md](autocon-6/CONTEXT.md)
- Sub-topic: [cisco/CONTEXT.md](cisco/CONTEXT.md)

## Process
1. Check [README.md](../README.md) for an existing entry before adding a new file.
2. Copy the matching template from `../_templates/` to `<kebab-case>.md`, or fold standalone URLs into `links.md` (`type: bookmark`).
3. Keep relative links valid and cite primary-source URLs.

## Outputs
- `<kebab-case>.md` — classified `network` entry with YAML frontmatter

## Check
Run `python build_toc.py && python build_toc.py --check` and `python -I _tools/links.py` from the workspace root; both must exit `0`.
