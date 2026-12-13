# 02_research - brief to ready-to-file entries

One job: answer the brief from its sources and draft the Topic entries, with every fact traceable to a source.

## Inputs
- Working (this run): `../raw/issue-<n>/brief.md`
- Working (this run): `../raw/issue-<n>/issue.md` (the sources the issue supplies)
- Reference (every run): `../../_meta/schema.md`
- Reference (every run): `../../_templates/note.md`, `../../_templates/runbook.md`, `../../_templates/bookmark.md`, `../../_templates/spec.md`
- Reference (every run): `../../README.md` (link to an existing entry instead of duplicating it)
- Reference (every run): `../../<topic>/CONTEXT.md` for each target Topic that already exists

Do NOT load: unrelated Topic folders, other runs, the whole repository.

## Process
1. Read `../raw/issue-<n>/check.md`; if it does not start with `pass`, stop and return to 01.
2. Read the sources named in the brief. Prefer primary sources (project docs, repositories, the paper or standard, the video page). If a source is unreachable, say so in `sources.md` and continue with the rest.
3. Draft one file per entry the brief lists, at `../raw/issue-<n>/draft/<topic>/<kebab-case>.md`. Copy the matching `../../_templates/` starter and fill its frontmatter (`type`, `summary`, `tags`, `updated`).
4. Keep it a lookup, not an essay: facts, commands, comparisons, and links. Put anything you could not verify under `## Open Questions`; never guess.
5. Write `../raw/issue-<n>/draft/sources.md`: one line per source, its URL, and which draft it backs.
6. Do not touch the real Topic folders or `README.md` in this stage.

## Outputs
- `../raw/issue-<n>/draft/<topic>/<entry>.md`
- `../raw/issue-<n>/draft/sources.md`
- `../raw/issue-<n>/review.md` - written when the person approves

## Check
The person reads `draft/` and answers: is this the research I wanted, and is anything wrong or missing? Edit the drafts in place. On approval write `../raw/issue-<n>/review.md` with first line `approved <YYYY-MM-DD>`, then file. On requested changes, write `changes: <what>` and revise; nothing is filed until the first line says approved.
