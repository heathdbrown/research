---
type: note
summary: The ordered AI Hero build chain - grilling, spec, tickets, implement, review, retro - with each stage's product, stop point, and known failure.
tags: [ai-agents, agent-skills, workflow, pipeline]
updated: 2026-12-12
---

# The Main Flow

Matt Pocock's "main build chain" is a fixed sequence where each stage consumes the previous stage's artifact. It is the spine of the [skill set](skill-map.md); everything else either feeds this chain, runs beside it, or is reference discipline it invokes.

```txt
grill-with-docs → to-spec → to-tickets → implement → code-review → retro
```

## Stage contracts

| # | Skill | Consumes | Produces | Stop and check |
|---|---|---|---|---|
| 1 | [`/grill-with-docs`](skill-map.md#shape-the-decision) | A fuzzy plan and a repo | Shared understanding; settled terms in `GLOSSARY.md`; ADRs for hard decisions | `GLOSSARY.md` changes term by term during the session; few or no ADRs; every question the code can answer was answered by reading it |
| 2 | [`/to-spec`](skill-map.md#turn-the-decision-into-work) | The same conversation, the glossary, the ADRs | One spec issue, with agreed test seams and an out-of-scope list | It writes instead of re-interviewing; it showed the seams before writing; you remember making every decision it states |
| 3 | [`/to-tickets`](skill-map.md#turn-the-decision-into-work) | The spec, or a wayfinder map | Tracer-bullet tickets sized to one fresh context window, each declaring blocking edges | Each ticket is a vertical slice, not a layer; the ready frontier is computable from closed blockers |
| 4 | [`/implement`](skill-map.md#build-and-verify) | One ticket, or a small spec | A commit on the current branch | Diff is one ticket's worth; a real `/tdd` call is visible; typechecks and single test files run repeatedly; one ticket per run |
| 5 | [`/code-review`](skill-map.md#build-and-verify) | The diff since a fixed point, the originating spec, the repo's standards | Findings on two axes: standards and spec fidelity | Findings cite the spec or a standard, not taste; the two axes ran in separate sub-agents and did not contaminate each other |
| 6 | [`/retro`](skill-map.md#keep-the-codebase-healthy) | This session's record, or a previous session's log | Candidate environment fixes, most severe first: pointer, check, standard, tool, access | Every candidate traces to a specific moment in the session; nothing is applied until you pick a candidate |

Stages 2 and 3 are the **multi-session branch**. The trigger for `/to-spec` is exactly "this build will not fit one agent session".

## Routing around the chain

| Situation | Route |
|---|---|
| Decided already, and it fits one context window | Skip spec and tickets: `/implement` directly after grilling |
| Not in a working directory at all | `/grill-me`, then `/implement` when there is somewhere to write |
| Too big to hold in one session (greenfield, large feature) | `/wayfinder` charts a map of decision tickets; when the map clears, `/to-spec #<map_issue>` rejoins the chain |
| A whole spec to build in one run | `/implement-spec` instead of per-ticket `/implement`: subagents work the ready frontier in isolated worktrees, merged onto one integration branch, then `/code-review` |
| Review handled out of band | Run `/code-review` in a fresh session against a fixed point; an agent reviewing its own code is biased toward its own solution |
| Code is built and you want a PR body | `/implement` commits to the branch; `/pr` shapes the body (smallest visual summary, before/after evidence, a merge-danger call: one-way or two-way door plus blast radius) |
| Unsure which skill the moment needs | `/ask-matt` |

## Known failure points

These are the places the chain is documented to break, each with the cheap defence:

- **Nothing closes the ticket.** `/implement` ends at the commit and never touches the work item, so acceptance boxes stay unchecked. On a dependency chain the frontier never advances. Close tickets yourself after each run.
- **Parallel `/implement` runs corrupt git.** Sessions share one working directory, one index, and one `HEAD`; reports include `--amend` landing on another session's commit, a vanished stash, and commits on the wrong branch. Use `/implement-spec` with worktrees instead; `refs/stash` is still shared.
- **Do not clear context between `/to-spec` and `/to-tickets`.** Re-fetching a large spec from the tracker can truncate it; run the two in the same window.
- **The spec is a snapshot.** Nothing keeps it in sync with implementation, and it is expected to drift then be thrown away. Lasting decisions belong in `GLOSSARY.md` and `docs/adr/`, not in an edited spec. If the spec surprises you, the grilling was too shallow.
- **Seams are agreed upstream or not at all.** `/tdd` refuses to test at an unconfirmed seam, but `/implement` does not negotiate one. Name them in the spec, or the run degrades to "just write the code".
- **`/to-spec` applies the `ready-for-agent` label.** AFK agents polling for that label may try to build the whole spec in one run; exclude the parent spec explicitly or remove the label after `/to-tickets`.
- **`grill-with-docs` can silently stop writing files.** Inside another orchestration layer, the interview runs while `GLOSSARY.md` and ADR writes do not. Check the working directory before trusting the session.

## References

- [Skill Map](skill-map.md) - every skill, grouped by role.
- [Overview](overview.md) - why the chain exists and how the set installs.
- [`/grill-with-docs`](https://www.aihero.dev/skills-grill-with-docs), [`/to-spec`](https://www.aihero.dev/skills-to-spec), [`/implement`](https://www.aihero.dev/skills-implement), [`/retro`](https://www.aihero.dev/skills-retro) - the pages the stage contracts are drawn from.
