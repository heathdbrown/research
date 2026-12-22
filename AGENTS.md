# Research Repository

Personal technical knowledge base structured with ICM (Interpretable Context Methodology) Topic shelves.

## Where Things Live

| Path | Role |
|---|---|
| [README.md](README.md) | Generated Index of every Topic and entry (`build_toc.py`) |
| [CONTEXT.md](CONTEXT.md) | Workspace contract: reading, filing, checks, layout rationale |
| [GLOSSARY.md](GLOSSARY.md) | Canonical domain terms (`Topic`, `Note`, `Runbook`, `Bookmark`, `Spec`, `Index`) |
| [_meta/schema.md](_meta/schema.md) | Frontmatter schema, naming rules, and shelf structure |
| [_templates/](_templates/) | Copyable starters for entries and Topic `CONTEXT.md` files |
| [_tools/links.py](_tools/links.py) | Verifies relative links and contract `## Inputs` paths |
| [build_toc.py](build_toc.py) | Regenerates and verifies [README.md](README.md) |
| [_intake/](_intake/CONTEXT.md) | Issue-to-Topic pipeline: brief, research, file, publish |
| `<topic>/` | Root-level Topic shelves, each with a `CONTEXT.md` contract |

## Route by Task

| Task | Go to | Stop / Check |
|---|---|---|
| Look up a topic or note | [README.md](README.md), then `<topic>/CONTEXT.md` | Open only the matching entry |
| Add or edit an entry | `<topic>/CONTEXT.md` and copy from [_templates/](_templates/) | Run `uv run python scripts/check.py` |
| Create a new Topic | Copy [_templates/topic-CONTEXT.md](_templates/topic-CONTEXT.md) to `<topic>/CONTEXT.md` | Add entry, rebuild Index, run checks |
| Research a topic from a GitHub Issue | [_intake/CONTEXT.md](_intake/CONTEXT.md) | Draft approved, then publish checks exit `0` |
| Verify workspace integrity | [scripts/check.py](scripts/check.py) ([build_toc.py](build_toc.py) + [_tools/links.py](_tools/links.py)) | `uv run python scripts/check.py` exits `0` |

## Rules

1. Never edit [README.md](README.md) by hand; rebuild it with `uv run python build_toc.py`.
2. Load only [README.md](README.md), the target Topic's `CONTEXT.md`, and the needed entry.

## Agent skills

### Issue tracker

GitHub issues in `heathdbrown/research` via the `gh` CLI. See [docs/agents/issue-tracker.md](docs/agents/issue-tracker.md).

### Domain docs

Single-context: `GLOSSARY.md` at the repo root; ADRs in `docs/adr/` when present. See [docs/agents/domain.md](docs/agents/domain.md).
