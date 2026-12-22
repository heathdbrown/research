---
type: note
summary: Toni Saradan uses an Excel-driven VLAN automation demo (and audience Q&A) to argue that automating is easy, but trusting data and defining explicit intent is the hard part.
tags: [network-automation, autocon-6, source-of-truth, source-of-intent, excel, gitops, validation]
updated: 2026-12-21
---

# Excel Is My Source of Truth: A Network Automation Horror Story — Toni Saradan (Network Automation Forum)

First-time conference talk by Toni Saradan (systems integrator Nil, Slovenia) using a deliberately terrifying demo — a spreadsheet wired directly to network deployment on `Ctrl+S` — to argue that **automation is easy, trusting the data is hard**. Quotes below are verbatim from the [auto-generated transcript](excel-source-of-truth-toni-saradan-transcript.txt) and cited by video timestamp.

## Key Points

### Why Excel keeps becoming the "source of truth"

- Introduces the villain: "Network Final version 7. Real final, swear to God, Excel." paired with "Control plus S" (1:46–1:55).
- Defends why teams reach for it: everyone already knows it, no new tooling or database is needed, and onboarding is near-instant — "my late grandma, she was using Excel to track when to drink which medicine. And it was so if she can do it, then everybody can." (2:51–3:16).
- In the demo (built on Containerlab and SR Linux, 4:11–4:16), a spreadsheet holds VLAN IDs, names, and descriptions, feeds a validation step ("the only redeeming quality ... because I could not skip it even here because my soul hurt", 3:42–3:52), generates config, and deploys on save.

### Where it breaks: ambiguous intent and failure modes

- When a user replaces rows in Excel and presses `Ctrl+S`, validation passes, config generates, and deployment succeeds — **wiping the old VLANs** because someone assumed full-replace semantics rather than add-only: "the intent, what did we want to accomplish? Did we want to remove everything that was there before on the device, all of the VLANs, or did we just want to add the new ones?" (4:58–5:05, 5:12–5:29).
- Lists classic spreadsheet hazards: someone sorting a column differently ("explosions everywhere probably", 5:34–5:39), copy-paste across customers (5:42–5:45), and concurrent saves ("what if two people try to do control S at the same time? Yeah, you don't know what's going to happen.", 5:50–5:56).
- Proposes a 5-question **autopsy checklist** for any automation solution (6:05–6:47):
  1. Who approved this change?
  2. Did somebody review it, and who actually made it?
  3. What did they want to accomplish?
  4. Do we have source control showing what was there before?
  5. Can we roll back?

### Core thesis and "modern" workflow

- "automation is fairly easy, especially today with AI. I mean this this whole thing can be generated with one prompt in 15 minutes. It can be running on your on your infrastructure. But the thing is to trust the data, that is that is the hardest part." (6:53–7:05).
- Advises strict upfront design (owners, consumers, schemas, plugins) while accepting that any source of truth will evolve beyond recognition in a few years (7:18–8:18).
- Outlines a Git-based "modern solution" (9:09–9:53): intent in Git → peer review → CI generates config → review generated config → pipeline deploys (with dedicated SoT apps like NetBox or Infrahub where appropriate; transcript: "egg box" / "infra hub", 7:54–8:00).
- Accepts reality: "there'll always be spreadsheets ... but we have to understand that this is not our source of truth unless we can define the intent properly." (10:05–10:17).
- Compares the demo to Frankenstein's monster: "the monster I think only only wanted to do good in the end, but that's what made make it very made it very dangerous." (10:53–11:01).

### Audience Q&A: spreadsheet alternatives, deltas, and "two truths"

- **Excel-like UIs**: Saradan knows no tool as pervasive as Excel without steep onboarding (12:40–13:21). An audience member suggests **Streamlit** tables backed by Python (13:23–13:50); another describes migrating a CSV master inventory into an API-backed system with labels (13:51–14:48).
- **Replace vs. merge**: Asked about declarative full-config replace vs. incremental snippets, Saradan says it depends on the resource — full override for NTP servers, add/merge/delete semantics for VLANs (14:49–17:12).
- **Two truths (intent vs. observed state)**:
  - One attendee asks whether the real source of truth is the spreadsheet or the running device config (17:56–18:12); Saradan answers intent must be primary because device configs are vendor-specific (18:16–18:35).
  - Grant (Appledore Research; transcript: "Apple door Research") frames it as two truths: "the truth of what you want the network to be and that's in your spreadsheet, that's your intent. And then there's the truth, which you may not like, of what the network is" (18:47–19:09).
  - Another attendee connects this to the AutoCon debate over **source of truth vs. source of intent** (19:37–19:50).
- **Making the monster worse**: Audience contributions include receiving a **SecureCRT config export** as a device inventory (17:23–17:44) and stakeholders **color-coding spreadsheet cells** instead of using boolean fields (19:51–20:31).
- Closing summary: "if you can, even if you lose the whole network, if you can go back to the whole network just from that, I think that is good enough." (20:59–21:04).

## Where It Stops

- The Containerlab/SR Linux demo is illustrative, not a production system ("nothing to do with any production", 15:24–15:28).
- Does not give a concrete migration blueprint from Excel/CSV to NetBox, Nautobot, or Infrahub — focuses on principles (explicit intent, validation, review, Git history, rollback).
- Only briefly floats using AI/natural language to populate Excel (11:10–11:36) as a joke/game for the room without demonstrating it.

## Claims to Verify

These are stated during the talk and recorded here as claimed, not independently verified:

- Nil being "the oldest Slovenian IT company" and building "Cisco Remote Labs" in 2001 with a Perl backend and Lotus Notes frontend (1:15–1:42).

## Related in This Repo

- [AutoCon 6 Overview](overview.md) — Playlist index and cross-cutting themes across all 21 AutoCon 6 talks.
- [Links](../links.md) — Networking automation bookmarks.

## Transcription Notes

Auto-generated YouTube captions contain several phonetic errors; quotes above are left as transcribed: "Sarajan" for Saradan (0:26), "Altocon" for AutoCon (3:26), "deploy.pi" for `deploy.py` (4:07), "egg box" for NetBox (7:56), "infra hub" for Infrahub (7:59), "Apple door Research" for Appledore Research (18:47), "Leon" (likely referring to Toni, 19:51), and "so the truth" for source of truth (2:19).

## References

- [Video: Toni Saradan - Excel Is My Source of Truth: A Network Automation Horror Story](https://youtu.be/3_rHV2SD9ls) (Network Automation Forum).
- [Verbatim transcript](excel-source-of-truth-toni-saradan-transcript.txt) — 592 timestamped segments (21:21), unedited.
