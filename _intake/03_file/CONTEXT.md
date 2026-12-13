# 03_file - file approved drafts and verify the workspace

One job: move the approved drafts into their Topic shelves, rebuild the Index, and prove the repository checks pass.

## Inputs
- Working (this run): `../raw/issue-<n>/draft/` (approved by the person)
- Reference (every run): `../../_meta/schema.md`
- Reference (every run): `../../_templates/topic-CONTEXT.md`
- Reference (every run): `../../<topic>/CONTEXT.md` for an existing target Topic
- Reference (every run): `../../_tools/links.py`

Do NOT load: other runs, unrelated Topics.

## Process
1. Re-read the draft. If the person asked for edits, apply them in `draft/` first, then continue.
2. If the target Topic exists, read its `CONTEXT.md` and stay inside its scope. If it is new, create `../../<topic>/` and copy `../../_templates/topic-CONTEXT.md` to `../../<topic>/CONTEXT.md`, replacing `<topic>` and the scope line.
3. Copy each draft entry to `../../<topic>/<kebab-case>.md`. If the draft only adds links, merge them into the Topic's existing `links.md` (`type: bookmark`) instead of creating a one-line file.
4. From the repository root, run `python3.14 build_toc.py` to rebuild `README.md`.
5. Run both checks from the repository root: `python3.14 build_toc.py --check` and `python3.14 -I _tools/links.py`.
6. Write `../raw/issue-<n>/file.md`: first line `pass` or `fail: <why>`, then every file touched as one backticked repo-relative path per line.

## Outputs
- `../../<topic>/<entry>.md`, plus `../../<topic>/CONTEXT.md` for a new Topic
- `../../README.md` (rebuilt)
- `../raw/issue-<n>/file.md` - verdict and file list

## Check
`python3.14 build_toc.py --check` and `python3.14 -I _tools/links.py` both exit `0`. On a fail, fix the filing; never edit the check or the generated Index by hand.
