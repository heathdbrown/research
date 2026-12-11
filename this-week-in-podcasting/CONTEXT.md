# this-week-in-podcasting - Dated podcast episode notes and takeaways

One job: hold `this-week-in-podcasting` entries (`note`, `runbook`, `bookmark`, `spec`), including per-episode podcast summaries.

## Inputs
- Reference: `../GLOSSARY.md`
- Reference: `../_meta/schema.md`
- Reference: `../_templates/`
- Source feed: [Python Bytes RSS](https://pythonbytes.fm/episodes/rss)
- Source integration page: [Python Bytes AI integration](https://pythonbytes.fm/ai-integration)
- Source feed: [The Pragmatic Engineer Podcast RSS](https://api.substack.com/feed/podcast/458709.rss)
- Source page: [The Pragmatic Engineer Podcast](https://newsletter.pragmaticengineer.com/podcast)

Do NOT load: unrelated Topic folders unless cross-linking a specific entry.

## Process
1. Check [README.md](../README.md) for an existing entry before adding a new file.
2. Copy the matching template from `../_templates/` to `<kebab-case>.md`, or fold standalone URLs into `links.md` (`type: bookmark`).
3. For Python Bytes, prefer the sync script to create/update per-episode notes:
   - `python this-week-in-podcasting/sync_python_bytes.py --limit 10`
   - Add `--include-transcript` to fetch a short transcript excerpt (slower).
   - Use `--force` only when intentionally regenerating an existing note.
4. For The Pragmatic Engineer, prefer the sync script to create/update per-episode notes:
   - `python this-week-in-podcasting/sync_pragmatic_engineer.py --limit 10`
   - Add `--include-transcript` to fetch a short transcript excerpt (slower).
   - Use `--force` only when intentionally regenerating an existing note.
   - Weekly catch-up (idempotent): run the same command on a schedule; existing notes are skipped unless `--force` is set.
5. Keep relative links valid and cite primary-source URLs (episode page, RSS, transcript/show-notes links).

## Outputs
- `<kebab-case>.md` — classified `this-week-in-podcasting` entry with YAML frontmatter
- `python-bytes-<episode>-<slug>.md` — synced Python Bytes episode summaries/notes
- `pragmatic-engineer-<slug>.md` — synced Pragmatic Engineer episode summaries/notes

## Check
Run `python build_toc.py && python build_toc.py --check` and `python -I _tools/links.py` from the workspace root; both must exit `0`.
