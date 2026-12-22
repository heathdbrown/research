---
type: note
summary: Pickup handoff for the Antigravity AutoCon 6 playlist batch (session 30b26537) where 2/5 summarizer subagents hit quota.
tags: [network-automation, autocon-6, handoff, icm]
---

# AutoCon 6 ICM batch - handoff

Pickup document for a new session to continue the AutoCon 6 playlist filing.

## Source session (Antigravity GUI)

- Conversation: `30b26537-9517-43ae-806c-6db489c9c90b`
- Conversation DB: `C:\Users\heath\.gemini\antigravity\conversations\30b26537-9517-43ae-806c-6db489c9c90b.db`
- Brain/scratch: `C:\Users\heath\.gemini\antigravity\brain\30b26537-9517-43ae-806c-6db489c9c90b\`
- Workspace: `C:\Users\heath\Projects\research`
- Request: "icm this playlist https://youtube.com/playlist?list=PLFKoHrj_TJ4I" (Network Automation Forum AutoCon 6, 21 talks)

## Goal

Create `network/autocon-6/` as a Topic sub-shelf: one structured note + one verbatim transcript per talk, a playlist `overview.md`, then rebuild/verify the repo index and links.

## Completed

- [x] `network/autocon-6/CONTEXT.md` created (sub-topic contract).
- [x] `network/CONTEXT.md` updated to link the `autocon-6/` sub-topic.
- [x] First talk moved into shelf and cross-linked: `agentic-networking-john-capobianco.md` + `agentic-networking-john-capobianco-transcript.txt`.
- [x] All 21 transcripts fetched (0 errors) into `network/autocon-6/` (source scratch: brain `...\scratch\playlist\transcripts\`).
- [x] 5 parallel summarizer subagents launched (4 talks each) to write the remaining 20 notes.

## Subagent batch outcome

Subagents hit Gemini quota exhaustion (`RESOURCE_EXHAUSTED` / 429, model `gemini-helium-medium`; quota reset reported as `2026-12-28T01:09:41Z`). 3 batches completed, 2 failed before producing notes.

| Batch | Subagent conversation | Status | Talks (note slug) |
|---|---|---|---|
| A | `873765b3-af73-4daa-b6fa-f308a0dd3bce` | completed (notes on disk) | `yang-python-urs-baumann`, `excel-source-of-truth-toni-saradan`, `pbj-method-maximilian-francis`, `microservices-mark-elias` |
| B | `6329a3a6-c7cb-45f8-9b4c-80dfd30046a5` | FAILED (quota 429) | `human-driven-ai-ryan-booth`, `digital-twinning-at-scale-russ-white`, `ai-upskilling-erika-dietrick`, `real-revolution-is-us-lynn-gates` |
| C | `cd56f40f-c47d-4072-8aeb-e4c2d488b14b` | completed (notes on disk) | `federating-nautobot-coakley-kala`, `network-automation-agentified-senad-palislamovic`, `disposable-lab-platform-craig-johnson`, `mock-devices-pieter-van-os` |
| D | `8c8b431c-5833-47f1-9187-48257dcfef2b` | completed (notes on disk) | `ai-evaluation-eric-chou`, `adoption-gap-accounting-gap-jonathon-davis`, `resumable-network-upgrades-joseph-nicholson`, `leading-through-radical-change-anna-claiborne` |
| E | `af6501d7-e6d4-4b80-bcec-2a39fa3ca745` | FAILED (quota 429) | `naf-framework-do-over-claudia-de-luna`, `what-should-you-build-damien-garros`, `autonomous-delivery-sean-mahoney`, `multi-agent-noc-internet2-karl-newell` |

## Current on-disk state (verified)

- Transcripts present: 21 (all talks).
- Notes present: 13 (12 batch-completed + `agentic-networking-john-capobianco`).
- Notes MISSING (8, Batch B + E):
  - `ai-upskilling-erika-dietrick.md`
  - `autonomous-delivery-sean-mahoney.md`
  - `digital-twinning-at-scale-russ-white.md`
  - `human-driven-ai-ryan-booth.md`
  - `multi-agent-noc-internet2-karl-newell.md`
  - `naf-framework-do-over-claudia-de-luna.md`
  - `real-revolution-is-us-lynn-gates.md`
  - `what-should-you-build-damien-garros.md`
- `overview.md`: MISSING (`CONTEXT.md` references it).

## Remaining work (pick up here)

1. Write the 8 missing notes (Batch B + E). Use `agentic-networking-john-capobianco.md` as the formatting template. Do 1-2 batches of 4; do NOT run `build_toc.py` / `links.py` while drafting notes.
2. Write `network/autocon-6/overview.md`: playlist index table (all 21 talks, links to note + transcript) + cross-cutting themes. Follow topic conventions (frontmatter `type: note`, summary, tags).
3. Rebuild + verify from repo root:
   - `python build_toc.py && python build_toc.py --check`
   - `python -I _tools/links.py`
   Both must exit `0`.
4. Commit only when asked.

## Note format rules (from batch prompt)

- Read the full transcript (chunk if >800 lines) before writing.
- YAML frontmatter: `type: note`; `summary:` single concise line (quote only if it contains `:`); `tags: [network-automation, autocon-6, ...]` lowercase kebab-case.
- Include speaker, title, URL, duration.
- Verbatim timestamped quotes as `(M:SS)` or `(H:MM:SS)`. Do not tidy auto-caption typos inside quotes; note them under `## Transcription Notes`.
- Escape literal `$` as `\$` in prose (not inside backticks).
- Do not run `build_toc.py` or `links.py` and do not modify other files during note drafting.

## Per-talk mapping (source of truth for the 20 batched talks)

| # | Transcript | Output note | Title | URL | Duration | Batch |
|---|---|---|---|---|---|---|
| 01 | `yang-python-urs-baumann-transcript.txt` | `yang-python-urs-baumann.md` | Urs Baumann - I YANG. Said No Python Developer Ever | https://youtu.be/EJnhBOjT2ag | 70:20 | A (done) |
| 03 | `human-driven-ai-ryan-booth-transcript.txt` | `human-driven-ai-ryan-booth.md` | Ryan Booth - Human Driven AI: Who's Actually Driving Your Network's AI? | https://youtu.be/QrCqQR8rSv0 | 35:39 | B (MISSING) |
| 04 | `digital-twinning-at-scale-russ-white-transcript.txt` | `digital-twinning-at-scale-russ-white.md` | Russ White - Digital Twinning at Scale | https://youtu.be/3p_an_7-rJA | 62:36 | B (MISSING) |
| 05 | `federating-nautobot-coakley-kala-transcript.txt` | `federating-nautobot-coakley-kala.md` | Joey Coakley & Jeff Kala - Compliance as an Enabling Constraint: Federating Nautobot | https://youtu.be/6G7wMXHIF0o | 32:06 | C (done) |
| 06 | `excel-source-of-truth-toni-saradan-transcript.txt` | `excel-source-of-truth-toni-saradan.md` | Toni Saradan - Excel Is My Source of Truth: A Network Automation Horror Story | https://youtu.be/3_rHV2SD9ls | 21:21 | A (done) |
| 07 | `network-automation-agentified-senad-palislamovic-transcript.txt` | `network-automation-agentified-senad-palislamovic.md` | Senad Palislamovic - Network Automation Agentified: Self-serving Network Deployments using AI Agents | https://youtu.be/B2uTK1w6LtM | 34:03 | C (done) |
| 08 | `disposable-lab-platform-craig-johnson-transcript.txt` | `disposable-lab-platform-craig-johnson.md` | Craig Johnson - What Building a Disposable Network Lab Platform Taught Me About Real Automation | https://youtu.be/2QBxtQETEfI | 35:44 | C (done) |
| 09 | `ai-evaluation-eric-chou-transcript.txt` | `ai-evaluation-eric-chou.md` | Eric Chou - Stop Funding Hallucinations: A Technologist's Guide to Business Success w/ AI Evaluation | https://youtu.be/MFKgJKlcmzo | 35:15 | D (done) |
| 10 | `mock-devices-pieter-van-os-transcript.txt` | `mock-devices-pieter-van-os.md` | Pieter van Os - Test Before You Touch the Network: Reproducing Real Device Behavior w/ Mock Devices | https://youtu.be/9J9REqJjLjg | 28:20 | C (done) |
| 11 | `adoption-gap-accounting-gap-jonathon-davis-transcript.txt` | `adoption-gap-accounting-gap-jonathon-davis.md` | Jonathon Davis - The adoption gap is an accounting gap: how to measure what your automation returned | https://youtu.be/euvPnxqzAeY | 31:50 | D (done) |
| 12 | `resumable-network-upgrades-joseph-nicholson-transcript.txt` | `resumable-network-upgrades-joseph-nicholson.md` | Joseph Nicholson - From Failure to Recovery: Designing Resumable Network Upgrade Automation | https://youtu.be/I-SMihB28e0 | 32:54 | D (done) |
| 13 | `leading-through-radical-change-anna-claiborne-transcript.txt` | `leading-through-radical-change-anna-claiborne.md` | Anna Claiborne - Leading Through Radical Change | https://youtu.be/kbsaEF1zQHo | 34:17 | D (done) |
| 14 | `naf-framework-do-over-claudia-de-luna-transcript.txt` | `naf-framework-do-over-claudia-de-luna.md` | Claudia De Luna - Let's Rewind: A Network Automation Do Over with the NAF Framework | https://youtu.be/VaXFhBgE3jw | 36:51 | E (MISSING) |
| 15 | `what-should-you-build-damien-garros-transcript.txt` | `what-should-you-build-damien-garros.md` | Closing Keynote - Damien Garros - What Should You Build When You Can Build Anything | https://youtu.be/eIYOZRDZtmo | 51:33 | E (MISSING) |
| 16 | `autonomous-delivery-sean-mahoney-transcript.txt` | `autonomous-delivery-sean-mahoney.md` | Sean Mahoney - Not Here to Replace You: Network Automation in the Age of Autonomous Delivery | https://youtu.be/fCiXLr8xhnU | 33:33 | E (MISSING) |
| 17 | `multi-agent-noc-internet2-karl-newell-transcript.txt` | `multi-agent-noc-internet2-karl-newell.md` | Karl Newell - Building a Multi-agent Network Troubleshooting Platform at Internet2 | https://youtu.be/lryvfSLkuww | 30:19 | E (MISSING) |
| 18 | `pbj-method-maximilian-francis-transcript.txt` | `pbj-method-maximilian-francis.md` | Maximilian Francis - The Peanut Butter & Jelly Method: Transforming Tasks into Automated Workflows | https://youtu.be/asuqh9uIgdo | 10:43 | A (done) |
| 19 | `ai-upskilling-erika-dietrick-transcript.txt` | `ai-upskilling-erika-dietrick.md` | Erika Dietrick - You Do It, I Do It, Teach It To Me: Using AI To Upskill Network Engineers | https://youtu.be/aL5S819V5M8 | 11:17 | B (MISSING) |
| 20 | `microservices-mark-elias-transcript.txt` | `microservices-mark-elias.md` | Mark Elias - Network Automation as a Series of Micro-Services | https://youtu.be/r7rlrmuTFjU | 6:04 | A (done) |
| 21 | `real-revolution-is-us-lynn-gates-transcript.txt` | `real-revolution-is-us-lynn-gates.md` | Lynn Gates - The Real Revolution Isn't AI; It's Us | https://youtu.be/Us8AlHdyRV4 | 14:09 | B (MISSING) |

Talk #02 (`agentic-networking-john-capobianco`, https://youtu.be/TvJg5ZLWMhQ, 36:35) was already written/moved by the main session and is present.

## Notes for the next session

- Shelf contract: `network/autocon-6/CONTEXT.md`; schema/templates: `_meta/schema.md`, `_templates/topic-CONTEXT.md`.
- Keep notes consistent with existing completed notes in this folder.
- `overview.md` should include a table linking every talk note + transcript.
- Do not hand-edit `README.md`; rebuild via `build_toc.py`.
