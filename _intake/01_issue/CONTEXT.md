# 01_issue - capture one Issue as a research brief

One job: fetch one Issue from `heathdbrown/research` verbatim, then write the brief that names what to research and where it will be filed.

## Inputs
- Working (this run): the Issue number the person names, for example `103`
- Reference (every run): `../_templates/brief.md`
- Reference (every run): `../../_meta/schema.md` (entry types and frontmatter)
- Reference (every run): `../../README.md` (check for an existing Topic or entry before proposing a new one)

Do NOT load: other runs under `../raw/`, unrelated Topic folders.

## Process
1. From the repository root, run `python3.14 _intake/_tools/issue.py <n>`. It fetches the issue and writes `../raw/issue-<n>/issue.md`, unchanged except for a header, and prints the path. Use `--list` to see open issue numbers.
2. Read `issue.md`. Copy `../_templates/brief.md` to `../raw/issue-<n>/brief.md` and fill every field. Use `../../README.md` to decide between an existing Topic and a new one.
3. If the body is empty or the title alone does not say what to find out, stop and ask the person before researching. Do not invent scope.
4. Record the supplied URLs as sources. Do not read or summarize them yet; that is 02's job.

## Outputs
- `../raw/issue-<n>/issue.md` - verbatim issue capture
- `../raw/issue-<n>/brief.md` - filled brief
- `../raw/issue-<n>/check.md` - brief verdict

## Check
A small model reads `brief.md` and answers four questions: which Topic, which entry types, which sources, and what counts as done. It writes `../raw/issue-<n>/check.md` with first line `pass` or `fail: <why>`. A fail stops the run here; edit the brief, not the check.
