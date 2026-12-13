---
type: note
summary: Public-beta bucket in mattpocock/skills - nine in-progress skills, including a writing pipeline, and how to install one directly.
tags: [ai-agents, agent-skills, beta, writing]
updated: 2026-12-12
---

# In-Progress Skills

`skills/in-progress/` is public beta: readable and installable, but excluded from the plugin and the public catalog, with no docs pages, and liable to change or disappear. The plugin will not give you these; install one directly:

```bash
npx skills@latest add mattpocock/skills --skill=<name>
```

| Skill | Job | Kind |
|---|---|---|
| `loop-me` | Grill yourself into implementable workflow specs over multiple sessions, using the current directory as state | user |
| `writing-beats` | Shape an article as a journey of beats: pick one, write only that beat, pivot, repeat | user |
| `writing-fragments` | Grill the user for fragments (heterogeneous writing nuggets) and append them to one document | user |
| `writing-shape` | Take raw material and shape it into an article paragraph by paragraph, arguing format choices | user |
| `claude-handoff` | Hand the conversation to a fresh background agent seeded with a summary via `claude --bg` | user |
| `setup-ts-deep-modules` | Wire dependency-cruiser into a TypeScript repo so each package is a deep module behind entry-point files | user |
| `software-factory` | Shared language for designing a software factory: the tasks it runs and the services it plugs into | user |
| `chief-of-staff` | Delegate to fresh subagents and record lessons in a dated wiki so the next session resumes the thread | user |
| `perfect-docs` | Target state for a library docs site: quick starts, Learn/Guides/Reference, one home per fact, checked examples | user |

The writing trio (`writing-fragments` -> `writing-shape` -> `writing-beats`) is a pipeline over prose, not code, and is the part most likely to be useful outside an engineering repo. `software-factory` is a vocabulary layer meant to run alongside a grilling session.

## Related

- [Overview](overview.md) - bucket layout and promotion rules.
- [Skill Map](skill-map.md) - the promoted skills, which are the stable set.
- [Misc Skills](misc.md) - the frozen bucket.

## References

- [In-progress bucket README](https://github.com/mattpocock/skills/blob/main/skills/in-progress/README.md)
- [Scope: new skills](https://github.com/mattpocock/skills/blob/main/.out-of-scope/new-skills.md)
