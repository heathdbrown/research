---
type: note
summary: Catalog of every AI Hero skill by role - setup, shaping, turning decisions into work, building, upkeep, and reference discipline.
tags: [ai-agents, agent-skills, catalog, reference]
updated: 2026-12-12
---

# Skill Map

Every skill in [AI Skills for Real Engineers](https://www.aihero.dev/skills), grouped by the job it does. `(user)` means you must type it; `(model)` means the agent may also reach for it on its own. The sequence that strings them together is [main-flow.md](main-flow.md).

## Route and setup

| Skill | Kind | What it does |
|---|---|---|
| `/ask-matt` | user | Router over the user-invoked skills: describe the situation, get the skill or flow that fits. |
| `/setup-matt-pocock-skills` | user | Configure the repo once: issue tracker, triage labels, where domain docs live. Required before the flow's tracker steps. |

## Shape the decision

Explore an open question until it becomes a decision the flow can build from.

| Skill | Kind | What it does |
|---|---|---|
| `/grill-me` | user | Relentless interview about a plan or design until every branch of the design tree is resolved. No repo required. |
| `/grill-with-docs` | user | The same interview aimed at a repo; writes settled terms to `GLOSSARY.md` as they resolve and ADRs to `docs/adr/` when a decision passes three gates. Head of the main chain. |
| `/wayfinder` | user | Plan an effort too big for one session as a shared map of decision tickets on the tracker, resolved one at a time. Rejoins the chain at `/to-spec`. |
| `/prototype` | model | Build a throwaway prototype to answer a design question: one shareable HTML file for state or logic, or several toggleable UI variations. |
| `/research` | model | Investigate a question against high-trust primary sources and leave a cited Markdown file in the repo; runs as a background agent. |
| `/domain-modeling` | model | Build and sharpen the domain model: challenge terms against the glossary, stress-test edge cases, update `GLOSSARY.md` and ADRs inline. |
| `/to-questionnaire` | user | Turn a decision you cannot answer alone into a Markdown questionnaire for the one person who can. It grills you about the send, not the subject. |

## Turn the decision into work

| Skill | Kind | What it does |
|---|---|---|
| `/to-spec` | user | Synthesize the conversation into one spec issue - no new interview. Agrees the test seams first and records what was deliberately refused. |
| `/to-tickets` | user | Cut a plan, spec, or conversation into tracer-bullet tickets that each fit one fresh context window, with explicit blocking edges. |
| `/triage` | user | Move raw issues through a state machine of triage roles so someone can pick them up. Uses the labels configured at setup. |

## Build and verify

| Skill | Kind | What it does |
|---|---|---|
| `/tdd` | model | Red-green-refactor, one vertical slice at a time, only at seams agreed in advance. |
| `/implement` | user | Build one ticket or small spec: drive `/tdd` at the seams, typecheck as it goes, run the full suite once, `/code-review`, then commit to the current branch. Never reopens the plan. |
| `/implement-spec` | user | Build a whole spec on one integration branch: run implementer subagents across the ready frontier in isolated worktrees, then `/code-review`. |
| `/code-review` | model | Two-axis review of the diff since a fixed point - **Standards** and **Spec** - run as parallel sub-agents so neither pollutes the other. |
| `/pr` | model | The shape a PR body takes: the smallest visual that makes the change clear, before/after evidence, and a merge-danger call. |
| `/diagnosing-bugs` | model | Disciplined loop for hard bugs and performance regressions: make a feedback loop go red on the bug, minimise, hypothesise, instrument, fix, regression-test. |
| `/wizard` | model | Generate an interactive bash wizard for steps only a human can take: provisioning, credentials or CI secrets, a third-party dashboard, a one-off migration. |

## Keep the codebase healthy

Generates or improves work; does not build features itself.

| Skill | Kind | What it does |
|---|---|---|
| `/improve-codebase-architecture` | user | Survey the code for deepening opportunities, present them as a visual HTML report, then grill through the one you pick. A survey, not a rescue - run it every few days. |
| `/retro` | user | Read a session, find where the agent struggled, and propose environment fixes most severe first: navigation pointer, automated check, reviewer standard, tool, or access. Proposes only. |

## Carry context and human workflows

| Skill | Kind | What it does |
|---|---|---|
| `/handoff` | user | Compact the current conversation into a handoff document so another agent can continue. |
| `/teach` | user | Teach a concept over multiple sessions, using the current directory as a stateful teaching workspace. |
| `/wait-what` | user | Re-pitch a message that did not land, in plain English, using the project's glossary vocabulary. |

## Reference discipline

The reusable layer other skills invoke or cite.

| Skill | Kind | What it does |
|---|---|---|
| `/grilling` | model | The interview primitive behind `/grill-me`, `/grill-with-docs`, `/triage`, `/wayfinder`, and `/improve-codebase-architecture`. |
| `/writing-for-agents` | model | How to write documents an agent reads: skills, `AGENTS.md` / `CLAUDE.md`, and anything reached by a pointer. |
| `/codebase-design` | model | Shared discipline and vocabulary for deep modules: a lot of behaviour behind a small interface, at a clean seam, testable through it. |

## Which one do I reach for?

| What you have | Reach for |
|---|---|
| A plan and a repo, settlable in one session | `/grill-with-docs` |
| A plan and no working directory | `/grill-me` |
| An effort too big to hold in one session | `/wayfinder` |
| A decision blocked on knowledge in someone else's head | `/to-questionnaire` |
| A decided build that spans several sessions | `/to-spec`, then `/to-tickets` |
| A decided change that fits one session | `/implement` |
| A hard bug or a performance regression | `/diagnosing-bugs` |
| A backlog nobody can act on | `/triage` |
| A codebase that feels muddier every week | `/improve-codebase-architecture` |
| A session that was harder than it should have been | `/retro` |
| Work to pass to another agent | `/handoff` |
| No idea which of these fits | `/ask-matt` |

## References

- [The main flow](main-flow.md) - the ordered chain these skills form.
- [Overview](overview.md) - install, invocation model, repo conventions.
- [Skill catalog](https://www.aihero.dev/skills-catalog) and [source README](https://github.com/mattpocock/skills) - upstream descriptions.
