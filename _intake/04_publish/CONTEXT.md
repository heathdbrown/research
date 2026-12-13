# 04_publish - commit, push, and close the issue

One job: publish only what passed 03, then record the commit on the issue.

## Inputs
- Working (this run): `../raw/issue-<n>/file.md` (first line must be `pass`; holds the paths to stage)
- Working (this run): `../raw/issue-<n>/review.md` (the person's approval from 02)
- Reference (every run): `../_tools/publish.py`

Do NOT load: unrelated Topics, other runs.

## Process
1. If `file.md` does not start with `pass`, or `review.md` does not start with `approved`, stop here.
2. From the repository root, run `python3.14 _intake/_tools/publish.py --issue <n> --topic <topic>`. Repeat `--topic` when the run touched more than one Topic.
   - The script repeats both repository checks.
   - It stages the exact paths 03 recorded in `file.md` (falling back to the named Topic folders when `file.md` is missing), plus `README.md`.
   - It commits `add <topic> research from issue #<n>` and pushes to `main`.
   - It comments the commit link on the issue and closes it.
   - Flags: `--dry-run` (checks and shows what would change), `--no-push`, `--no-close`.
3. Read the printed log; the same content is written to `../raw/issue-<n>/publish.md`.

## Outputs
- A commit on `origin/main`
- `../raw/issue-<n>/publish.md` - commit hash, commit URL, issue state

## Check
`git log origin/main -1` shows the run's commit and `gh issue view <n>` shows the issue closed (unless `--no-close`). If either is missing, re-run the script; it stages nothing when there is no diff and refuses to publish when a check fails.
