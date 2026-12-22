# Topic Intake - one GitHub Issue in, filed research out

One job: take one Issue from `heathdbrown/research`, research it, file the result as Topic entries, verify, and publish. One issue is one run.

## Inputs
- Working (this run): the Issue number the person names (for example `work issue 103`)
- Reference (every run): `../_meta/schema.md`
- Reference (every run): `../_templates/`
- Reference (every run): `../_templates/brief.md` (copy source for `raw/issue-<n>/brief.md`)
- Reference (every run): `../GLOSSARY.md`
- Reference (every run): `../README.md` (Index of existing Topics and entries)
- Reference (every run): `_tools/issue.py`, `_tools/publish.py`

Do NOT load: other runs under `raw/`, unrelated Topic folders, or the whole repository.

## Process
1. `01_issue` - capture the issue verbatim and write `raw/issue-<n>/brief.md` (copy from `../_templates/brief.md`).
2. `02_research` - answer the brief from its sources into `raw/issue-<n>/draft/`; stop for the person's review.
3. `03_file` - copy the approved drafts into their Topic (creating the Topic if new), rebuild the Index, run the repo checks.
4. `04_publish` - commit the Topic and `README.md`, push, comment on the issue, close it.

Stages 03 and 04 start only after the person approves the drafts.

## Outputs
- `raw/issue-<n>/` - one run record per issue: `issue.md`, `brief.md`, `check.md`, `draft/`, `review.md`, `file.md`, `publish.md`
- `<topic>/<entry>.md` and (for a new Topic) `<topic>/CONTEXT.md` - the filed research
- `../README.md` - rebuilt Index

## Dashboard
Status is what exists in `raw/issue-<n>/`:

| Last file present | State |
|---|---|
| `issue.md` | captured, not briefed |
| `brief.md` + `check.md` = `pass` | ready to research |
| `draft/` without `review.md` | waiting for the person's review |
| `review.md` = `approved` | approved, ready to file |
| `file.md` first line `pass` | filed and verified, ready to publish |
| `publish.md` | done |

## Layout exception
Run records live in one `raw/issue-<n>/` folder instead of a per-stage `output/`. The unit of work is the issue: a person checking on issue 103 opens one folder and sees it from capture to publish. Naming it `raw/` is deliberate - `_tools/links.py` skips any `raw/` folder, so unfinished drafts never fail the repo-wide link check, and the folder is gitignored.

## Check
All four stages are done when `raw/issue-<n>/publish.md` exists, `git log origin/main -1` shows the run's commit, and the issue is closed. Run the repo workspace check as `uv run python scripts/check.py` (see [../CONTEXT.md](../CONTEXT.md#check)).
