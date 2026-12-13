---
type: note
summary: The Home Repo pattern — one repo holding shared skills, AGENTS.md and docs, with navigation pointers to every other repo.
tags: [ai-agents, agents-md, skills, repo-structure, context-engineering]
updated: 2026-12-12
---

# The Home Repo Pattern

Source: [The Home Repo Pattern](https://www.aihero.dev/the-home-repo-pattern) (AI Hero, Matt Pocock, updated 2026-11-12).

A **Home Repo** is one git repository holding the material shared across projects — skills, `AGENTS.md`, steering files, common docs, and tooling — plus a navigation pointer to each of your other repos. You start agent sessions in the Home Repo, so the agent can see the whole estate and open or clone the other repos as needed.

## The Problem It Solves

An agent started inside one repo sees only that repo. When a feature spans several repos, every repo ends up with its own copy of the skills and agent setup, and nobody has the overview. A Home Repo gives one home for steering files and tooling, one place to run agents, and the ability to make sweeping multi-repo changes from a single session.

## Split: What Goes Where

| Location | Contents |
|---|---|
| Home Repo | Skills used across repos, `AGENTS.md` with repo pointers, coding standards, glossary, system-wide decisions, small Markdown wiki, tooling/CLI |
| Each child repo | Anything true of that repo alone: its own `AGENTS.md`, build and test commands, repo-specific docs |

Coding standards are the first document worth sharing — one universal set transfers across projects. Code, history, remotes and issue trackers stay in their own repos.

## Navigation Pointers

`AGENTS.md` carries one line per repo: name, what it is, local path, and where to clone from if missing.

```md
## Other Repos

Storefront (Next.js app): ~/repos/acme/storefront. Clone from git@github.com:acme/storefront.git if missing.
Payments API: ~/repos/acme/payments-api. Read its AGENTS.md before changing it.
```

The agent uses the local copy if it exists and clones it if not. Some setups clone child repos inside the Home Repo and `.gitignore` them.

## Why a Repo and Not a User Skills Folder

`~/.claude/skills` is a stopgap. A Home Repo is a project: skills are versioned with git, a team can share it, and everyone runs agents from the same place. Put the pointers in whichever file the harness loads at session start — `AGENTS.md` by convention, `CLAUDE.md` for Claude Code, with a one-line pointer if both are needed.

## Scale

- **~20 repos**: one pointer per repo in `AGENTS.md` is fine.
- **~400 repos**: too many decisions. Use progressive disclosure — one pointer per business area (`repos/billing.md`, `repos/storefront.md`), each listing its repos.
- **Thousands**: a skills marketplace makes more sense than pointers.
- **Submodules** work at 5–10 repos, but plain pointers do the same job without the overhead.
- A monorepo is preferable when you can have one; the Home Repo is the fallback when public/private mixing or team politics rules that out.

## Working Across Repos

- Sessions start in the Home Repo, including grilling sessions for cross-repo features.
- Each repo is cloned once; each feature gets a worktree inside that clone, so several agents can work in one repo concurrently.
- Issues stay in each repo's tracker; the agent can read them together from the Home Repo.
- Teams share the Home Repo itself; everyone runs their agents in it.
- In CI (a software factory), the Home Repo goes in the sandbox and clones the other repos on demand.

## Setup Prompt

Paste into a new session started in the folder that holds your repos. The agent inventories, grills you in numbered rounds with recommended answers, and reads only until you approve the plan.

```md
Set up a Home Repo with me: one git repo that holds my shared skills,
AGENTS.md and shared docs, and points at my other repos. I'll run my agent
from it.

## How to work
- Look up every fact yourself (filesystem, git, gh), using subagents for
  wide searches. Bring me only decisions.
- Put decisions to me in rounds. Number each question, give your
  recommended answer, and word it so "yes" accepts it. A question that
  depends on one still open waits for a later round.
- Until I approve the plan in Step 3, only read.
- Secrets stay where they are: leave .env and other secret files unread.

## Step 1: Inventory the repos
Find every git repo under my home directory, skipping dependency folders.
Record path, remote, visibility and last commit date. First round: which
repos to point at (recommend recent commits); where the Home Repo lives
and whether new or existing (recommend new private beside the others);
personal or shared with a team; which file the harness loads (AGENTS.md,
CLAUDE.md or both).

## Step 2: Inventory the shared material
Across chosen repos and user-level skill folders (~/.claude/skills), list
every skill (folder with SKILL.md), every AGENTS.md/CLAUDE.md, and every
agent-facing doc (coding standards, glossaries, ADRs). Sort each into
exactly one bucket: shared, duplicate (diff and mark newest), repo-specific,
installed.

## Step 3: Agree the plan
Show a table: item, current location, destination. Shared and duplicate go
to the Home Repo (one copy, newest); repo-specific stays; installed stays.
Below it show the proposed AGENTS.md with an "Other Repos" section, one
pointer per repo, plus hints. Past ~20 repos, group pointers into one file
per area. Settle open items in further rounds until I approve.

## Step 4: Apply the plan
1. Create the Home Repo and AGENTS.md; add a one-line pointer file if the
   harness loads a different name.
2. Copy each shared item in, keeping skill folders whole.
3. In each child repo, on a new local branch, remove the copies that moved.
4. Commit in the Home Repo. Pushing is my call.
Report each row's outcome, branches created, and anything skipped with the
reason.
```

## Related in This Repo

- [Interpretable Context Methodology](interpretable-context-methodology.md) — Folder structure as agentic architecture; a Home Repo applies the same "routing file points down" idea across repos.

## References

- [The Home Repo Pattern](https://www.aihero.dev/the-home-repo-pattern) — AI Hero, with the copyable setup prompt.
