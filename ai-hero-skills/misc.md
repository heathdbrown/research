---
type: note
summary: Frozen misc bucket in mattpocock/skills - four unmaintained tools kept for reference and excluded from the plugin.
tags: [ai-agents, agent-skills, tooling]
updated: 2026-12-12
---

# Misc Skills (Frozen)

`skills/misc/` holds tools Matt keeps around but rarely uses. The bucket is frozen and unmaintained: every issue against it is closed, and it is excluded from the plugin and the public catalog. Read these as reference implementations, not as maintained product.

| Skill | Job |
|---|---|
| `git-guardrails-claude-code` | Set up Claude Code hooks that block dangerous git commands (push, `reset --hard`, clean) before they run |
| `migrate-to-shoehorn` | Migrate test files from `as` type assertions to `@total-typescript/shoehorn` |
| `scaffold-exercises` | Create exercise directory structures with sections, problems, solutions, and explainers |
| `setup-pre-commit` | Set up Husky pre-commit hooks with lint-staged, Prettier, type checking, and tests |

Each lives at `skills/misc/<skill-name>/SKILL.md`. `git-guardrails-claude-code` also ships `scripts/block-dangerous-git.sh`, which is the useful part to copy if you only want the guardrail without the setup skill.

## Related

- [Overview](overview.md) - bucket layout and promotion rules.
- [Skill Map](skill-map.md) - the promoted skills, which are the maintained set.
- [In-Progress Skills](in-progress.md) - the public-beta bucket.

## References

- [Misc bucket README](https://github.com/mattpocock/skills/blob/main/skills/misc/README.md)
- [Scope: frozen misc skills](https://github.com/mattpocock/skills/blob/main/.out-of-scope/frozen-misc-skills.md)
