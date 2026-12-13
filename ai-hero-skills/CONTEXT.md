# ai-hero-skills - Matt Pocock's AI Hero skill set

One job: hold entries describing [AI Skills for Real Engineers](https://www.aihero.dev/skills), the public agent-skill system by Matt Pocock ([mattpocock/skills](https://github.com/mattpocock/skills)), plus its two non-promoted buckets.

## Inputs
- Reference: `../GLOSSARY.md`
- Reference: `../_meta/schema.md`
- Reference: `../_templates/`

Do NOT load: unrelated Topic folders unless cross-linking a specific entry.

## Reading Order

1. [overview.md](overview.md) - what the set is, how it installs, why it is shaped this way.
2. [main-flow.md](main-flow.md) - the ordered idea-to-ship chain and where each step stops.
3. [skill-map.md](skill-map.md) - every promoted skill by role, plus the "which one do I reach for" table.
4. [misc.md](misc.md) - the frozen bucket of unmaintained tools.
5. [in-progress.md](in-progress.md) - the public-beta bucket and direct install command.
6. [links.md](links.md) - primary URLs for the catalog, docs, and changelog.

## Process
1. Use [main-flow.md](main-flow.md) when sequencing work; use [skill-map.md](skill-map.md) when choosing a single skill.
2. Keep promoted-skill descriptions in [skill-map.md](skill-map.md) and refer to them by name elsewhere; the two non-promoted buckets get their own entries because the public catalog excludes them.
3. When Matt ships a new version, update [overview.md](overview.md) (version line) and the affected entry, then bump `updated:`.

## Outputs
- `<kebab-case>.md` - classified `ai-hero-skills` entry with YAML frontmatter

## Check
Run `python build_toc.py && python build_toc.py --check` and `python -I _tools/links.py` from the workspace root; both must exit `0`.
