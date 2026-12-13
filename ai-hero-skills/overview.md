---
type: note
summary: Matt Pocock's AI Skills for Real Engineers - a composable agent-skill set, its install paths, and the four failure modes it targets.
tags: [ai-agents, agent-skills, matt-pocock, workflow]
updated: 2026-12-12
---

# AI Skills for Real Engineers (Overview)

Source: [AI Skills for Real Engineers](https://www.aihero.dev/skills) by Matt Pocock. Skills source: [mattpocock/skills](https://github.com/mattpocock/skills). Current release: **v1.3** (Oct 5, 2026).

A public set of ~30 agent skills for doing real engineering with an AI agent, not vibe coding. Deliberately the opposite of frameworks such as GSD, BMAD, or Spec-Kit: those own the process, this set is small, composable, editable, and model-agnostic. Skills are plain `SKILL.md` files an agent reads, each one a workflow the author already runs by hand.

## Install

Pick **one** route per agent. Installing both routes gives you every skill twice.

| Route | Command | Updates |
|---|---|---|
| skills.sh (editable files in the project) | `npx skills@latest add mattpocock/skills` | by hand: `npx skills update` |
| Claude Code plugin | `claude plugin install mattpocock-skills@claude-plugins-official` | automatic |
| Codex / Copilot plugins | marketplace add + plugin add from `mattpocock/skills` | automatic |
| Any other agent (Cursor, opencode, Windsurf, ...) | `npx skills@latest add mattpocock/skills -a <agent>` | `npx skills@latest update` |

Then run **`/setup-matt-pocock-skills` once per repo**. It asks which issue tracker to use (GitHub, GitLab, local markdown under `.scratch/`, or something you describe), which labels you apply when triaging, and where generated docs should live. `/to-spec`, `/to-tickets`, `/implement`, `/triage`, and `/code-review` all depend on that configuration.

The top-level router is **`/ask-matt`**: describe the situation, and it names the skill or flow that fits.

## Four failure modes it targets

| Failure | Fix | Skills |
|---|---|---|
| The agent did not do what I want (misalignment) | Interrogate the plan before building - a grilling session | `/grill-me`, `/grill-with-docs` |
| The agent is too verbose (no shared language) | A project glossary and ADRs, so one word replaces twenty | `/grill-with-docs`, `/domain-modeling` |
| The code does not work (no feedback loops) | Types, browser access, and red-green-refactor; a disciplined debugging loop | `/tdd`, `/diagnosing-bugs` |
| We built a ball of mud | Design attention on every change; survey for deepening opportunities | `/to-spec` (seams), `/improve-codebase-architecture`, `/codebase-design` |

The unifying claim: agent speed also accelerates software entropy, so engineering fundamentals (alignment, shared vocabulary, feedback loops, module design) matter more, not less.

## Invocation model

Skills split on one axis - who can invoke them:

- **User-invoked** skills are reachable only when you type them (e.g. `/grill-me`); their job is orchestration and judgement.
- **Model-invoked** skills can be reached by the agent automatically when the task fits; they hold reusable discipline.
- A user-invoked skill may invoke model-invoked skills, never another user-invoked skill.

So `/grill-with-docs` is a one-line delegation to `/grilling` (the interview) plus `/domain-modeling` (the writing); installing it alone gets you a skill that half-works. The chain in [main-flow.md](main-flow.md) is user-invoked end to end.

## Conventions the set writes into a repo

- `GLOSSARY.md` - the project's own vocabulary, at the root or per context (with `GLOSSARY-MAP.md` when multi-context). Renamed from `CONTEXT.md` in v1.3. Holds no spec and no implementation detail.
- `docs/adr/` - one ADR per decision that is hard to reverse, surprising without context, and a real trade-off. Most decisions do not qualify.
- `CODING_STANDARDS.md` - rules for the **reviewer** agent. New standards go here, not into `AGENTS.md`, because the implementer already carries the most context pressure.
- `AGENTS.md` / `CLAUDE.md` - navigation pointers only. `retro` actively proposes deleting no-op lines from them.

## Why it reads like ICM

The set is itself folder-shaped orchestration: a small routing skill (`/ask-matt`), a fixed sequence where each step's output is the next step's input, stages that stop on a named check, and reference discipline kept apart from run-specific work. The parallel to the workspace layout in this repo is the subject of [Interpretable Context Methodology](../ai/interpretable-context-methodology.md); the difference is that Matt encodes it in skill files rather than numbered folders.

## Related

- [Main Flow](main-flow.md) - the idea-to-ship chain in order.
- [Skill Map](skill-map.md) - all promoted skills by role.
- [Misc Skills](misc.md) - the frozen bucket of unmaintained tools.
- [In-Progress Skills](in-progress.md) - the public-beta bucket.
- [Links](links.md) - source pages and install docs.

## References

- [AI Skills for Real Engineers](https://www.aihero.dev/skills) - catalog landing page.
- [mattpocock/skills](https://github.com/mattpocock/skills) - source repository and full README.
- [v1.3 changelog](https://www.aihero.dev/skills/skills-changelog-v13-implement-spec-pr-retro-and-glossary-md) - `/implement-spec`, `/pr`, `/retro`, `GLOSSARY.md` rename.
