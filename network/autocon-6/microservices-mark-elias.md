---
type: note
summary: Mark Elias shares a 3,000-router AT&T case study showing how repurposing small audit, template, and multi-threaded push tools turned a 3–4 month manual job into 17 hours across 2 days.
tags: [network-automation, autocon-6, microservices, network-management, templates, scale]
updated: 2026-12-21
---

# Network Automation as a Series of Micro-Services — Mark Elias (Network Automation Forum)

Short lightning talk (5:56) by Mark Elias recounting a ~12-year-old AT&T engagement updating 3,000 routers across multiple deployment models by chaining existing small automation tools ("microservices") out of their original order — specifically using a remediation tool to emit **templates** rather than final configs. Quotes below are verbatim from the [auto-generated transcript](microservices-mark-elias-transcript.txt) and cited by video timestamp.

## Key Points

### The problem: 3,000 routers, no centralized source of truth

- Needed to add a specific sub-interface across **3,000 routers** spanning multiple device types and **~8 different deployment models** (0:08–0:18, 1:55–2:00).
- "Target interface was defined only in the present router configs. So, we didn't have any kind of database that we could update" (0:18–0:25).
- Because there was no centralized database/CMDB (transcript: "no centralized SIM"), backed-up running configs served as the de facto source of truth (1:31–1:42).

### The circular tool chain and the key repurposing trick

- Frames the existing tools as a **network management cycle** (0:36–1:17):
  1. **Query/backup** the device (source of truth).
  2. **Audit/parse** the config with a generalized regex-based audit tool.
  3. **Fix/remediate** via a tool that normally outputs configuration changes — or generate fresh/incremental configs by combining a **source of intent** (new data) with templates.
  4. **Deliver** via a multi-threaded push tool.
- **Key twist**: instead of having the fix tool output final configuration changes directly, they repurposed it to **generate a per-device template** capturing the right device type and existing target interface (2:08–2:26).
- Then fed incoming data (IP addresses, VLAN IDs, etc.) + those generated templates into the config generator to produce individual incremental config files (2:26–2:40).
- Pushed incrementally via a multi-threaded delivery tool; after bumping up management-link bandwidth for the customer, they ran **50 changes simultaneously** (2:43–3:22).

### Results and lessons

- **Timeline**: ~1 hour to run the audit code across sample models (regex-based, 3:27–3:42), ~2 hours of spot-checking before rollout (3:55–4:03), and **~17 hours / two days total** to complete the job (4:05–4:11).
- **Per-device speed**: ~20 seconds per device, compared to **3–4 months budgeted** manually (4:34–4:45).
- **Fallout**: ~0.5% ("about 10 or 15 routers") failed because of a **9th deployment model** the customer hadn't disclosed — echoing the previous talk on planning and discovery; those exceptions were handled manually (4:12–4:31).
- **Connection to modern agentic/plugin architectures**: "I don't care whether you call them plugins, microservices, agents. There's a lot of things that we're doing today and it's just a matter of how you actually put all the tools together to make it work." (5:04–5:12).
- "we took things out of sequence, reform the the LEGO blocks into a different structure and were able to make this all happen." (5:29–5:35).

## Where It Stops

- Very short war-story lightning talk (5:56); no code, tool names, schemas, or architecture diagrams are described verbally.
- Does not cover rollback handling, concurrency safety/rate-limiting beyond bumping link bandwidth, or how verification was done post-push.

## Claims to Verify

These are stated during the talk and recorded here as claimed, not independently verified:

- Historical AT&T engagement metrics: 3,000 routers, ~8 deployment models, 50 concurrent pushes, ~17 hours over 2 days (~20 seconds/device), ~0.5% fallout (10–15 routers), and 3–4 months budgeted manually (0:11, 1:56, 3:10, 4:06–4:45).

## Related in This Repo

- [AutoCon 6 Overview](overview.md) — Playlist index and cross-cutting themes across all 21 AutoCon 6 talks.
- [Links](../links.md) — Networking automation bookmarks.

## Transcription Notes

Auto-generated YouTube captions contain a couple of phonetic errors; quotes above are left as transcribed: "no centralized SIM" (likely CMDB or CIM, 1:31–1:33) and "We to know" (missing "had", 1:59).

## References

- [Video: Mark Elias - Network Automation as a Series of Micro-Services](https://youtu.be/r7rlrmuTFjU) (Network Automation Forum).
- [Verbatim transcript](microservices-mark-elias-transcript.txt) — 166 timestamped segments (5:56), unedited.
