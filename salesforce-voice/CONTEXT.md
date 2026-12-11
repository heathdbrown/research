# salesforce-voice - Salesforce Voice with Partner Telephony Developer Guide

One job: hold `salesforce-voice` entries (`note`, `runbook`, `bookmark`, `spec`) distilled from the Salesforce Voice with Partner Telephony Developer Guide.

## Route by Task

| Task | Open |
|---|---|
| Editions, architecture, voice resiliency, recent guide changes | [overview-and-architecture.md](overview-and-architecture.md) |
| Dev Hub, 2GP packaging, Quick Start, scratch/production org setup | [package-and-org-setup.md](package-and-org-setup.md) |
| Demo connector, Connector API, SSO, login page, LMS, Voice Toolkit API | [connector-and-authentication.md](connector-and-authentication.md) |
| Inbound/outbound calls, callbacks, dialers, phone book, voicemails, multiparty | [call-start-and-dialing.md](call-start-and-dialing.md) |
| Queues/groups, transcription, signals, supervisor, recordings, ACW, MOS, devices | [during-and-post-call-actions.md](during-and-post-call-actions.md) |
| Omni-Channel flows, mapping, status sync, Unified Routing, call transfers | [routing-and-transfers.md](routing-and-transfers.md) |
| `service_cloud_voice` Apex interfaces, Connector API, ECI, scenario diagrams | [apex-and-connector-api-reference.md](apex-and-connector-api-reference.md) |
| Connector logs, Summer '26 demo storage REST debug, common errors | [troubleshooting.md](troubleshooting.md) |
| Official docs, companion guides, and GitHub repositories | [links.md](links.md) |

## Inputs
- Reference: `../GLOSSARY.md`
- Reference: `../_meta/schema.md`
- Reference: `../_templates/`

Do NOT load: unrelated Topic folders unless cross-linking a specific entry.

## Process
1. Check [README.md](../README.md) for an existing entry before adding a new file.
2. Copy the matching template from `../_templates/` to `<kebab-case>.md`, or fold standalone URLs into `links.md` (`type: bookmark`).
3. Keep relative links valid and cite primary-source URLs.

## Outputs
- `<kebab-case>.md` — classified `salesforce-voice` entry with YAML frontmatter

## Check
Run `python build_toc.py && python build_toc.py --check` and `python -I _tools/links.py` from the workspace root; both must exit `0`.
