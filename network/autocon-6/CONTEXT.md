# network/autocon-6 - Network Automation Forum AutoCon 6 talks and transcripts

One job: hold structured talk notes and verbatim transcripts from the [AutoCon 6 YouTube playlist](https://youtube.com/playlist?list=PLFKoHrj_TJ4I) (21 talks).

## Inputs
- Reference: `../../GLOSSARY.md`
- Reference: `../../_meta/schema.md`
- Reference: `../../_templates/`
- Reference: `overview.md` (playlist index and cross-cutting themes)

Do NOT load: unrelated Topic folders or all 21 transcripts at once when reading a single talk.

## Process
1. Check [overview.md](overview.md) for the talk index before opening an individual note.
2. Each talk note (`<kebab-case>.md`, `type: note`) sits alongside its verbatim auto-generated transcript (`<kebab-case>-transcript.txt`).
3. Keep relative links valid and cite verbatim quotes by video timestamp.

## Outputs
- `overview.md` — AutoCon 6 playlist index, talk table, and cross-cutting themes
- `<kebab-case>.md` — classified talk note with YAML frontmatter
- `<kebab-case>-transcript.txt` — unedited timestamped transcript (not indexed in `README.md`)

## Check
Run `python build_toc.py && python build_toc.py --check` and `python -I _tools/links.py` from the workspace root; both must exit `0`.
