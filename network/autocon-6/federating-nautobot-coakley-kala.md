---
type: note
summary: Joey Coakley (Microsoft) and Jeff Kala (Network to Code) on federating segmented Nautobot instances through Azure Cosmos DB and Nautobot SSoT with explicit soft deletes.
tags: [network-automation, autocon-6, nautobot, ssot, diffsync, cosmos-db, compliance]
updated: 2026-12-21
---

# Joey Coakley & Jeff Kala — Compliance as an Enabling Constraint: Federating Nautobot

Talk at AutoCon 6 (Network Automation Forum) by Joey Coakley (network automation for Microsoft's critical infrastructure, speaking from personal experience) and Jeff Kala (architect at Network to Code) on synchronizing data between segmented Nautobot instances without violating network boundaries or relying on recurring security exceptions. Quotes below are verbatim from the [auto-generated transcript](federating-nautobot-coakley-kala-transcript.txt) and cited by video timestamp.

## Key Points

### Framing: constraints, exceptions, and complexity as currency

- Opens with the premise that compliance is "kind of a fancy way of saying you play the hand of cards you were dealt." (0:07–0:12).
- Warns that "exceptions are a debt that you will need to uh need to pay eventually." (1:02–1:07), noting that organizations rarely grant perpetual exceptions ("you get an exception for 6 months and then we have to have this conversation again for eternity", 11:03–11:05).
- Frames "complexity as almost like the currency for design." (5:39–5:44): compliance, scale, and features are "all just as being purchased with complexity." (6:12–6:16).
- The ceiling is operational, not theoretical: "yeah, we could but should we? Like who wants to get that call at 2:00 in the morning about whatever this thing is?" (6:34–6:41).

### Two requirements and two Nautobot roles

- **Honor network boundaries**: multiple global networks should not talk to one another on either the data plane or the management plane (1:54–2:12). A single tool that can reach all of them "becomes a very high value target." (2:19–2:21).
- **A source of truth needs to actually be true**: "we can't rely on humans to do that." (2:34–2:36). Making all changes strictly through the source of truth avoids drift, "while that is true, it is a layer eight problem and not solved by engineering." (2:52–2:57).
- Distinguishes two functional Nautobot roles:
  - **Automation platform** (southbound, high-security area): "how we do a thing" — running scripts with RBAC, logging, auditing, monitoring, and direct device access (3:10–3:31, 9:37–9:45). Authoritative owner for discovered operational objects like devices, interfaces, and IPs (4:32–4:56).
  - **Data platform** (northbound, single global instance): source of truth, inventory, and organizational reference data (manufacturers, device types, contracts, lifecycle management) (3:34–3:40, 4:58–5:10, 12:50–12:55).
- Problem statement: "how do you do that when those systems by design cannot talk to one another?" (4:07–4:16), needing bidirectional sync without direct Nautobot-to-Nautobot traffic (4:17–4:22, 5:13–5:15).

### Three architectures evaluated

1. **Message bus / pub-sub (rejected)**: instances publish real-time change events to topics via a private endpoint (6:46–7:26). Meets network boundary requirements, but creates too many buses for a team of "network engineers and architects. We're not primarily software engineers." (7:39–7:40), requires custom code, and does not fit Nautobot Single Source of Truth (SSoT) / DiffSync's load-diff-sync model (7:56–8:33).
2. **Single Nautobot with segmented Celery/Kubernetes workers (rejected)**: multi-homes one Nautobot instance with privileged workers southbound and data-platform workers northbound (8:36–9:07). Bends segmentation rules by giving the central instance "an attack surface in an area that I don't want it to have an attack surface in, and it has line of sight to my devices." (9:24–9:30). Also fights SSoT's outbound-only execution model, requiring inbound-style exceptions from northbound into high-security areas (10:12–10:54).
3. **Shared NoSQL state store — Azure Cosmos DB (chosen)**: keeps the private-endpoint decoupling of a message bus, but stores **state** instead of real-time events (11:09–11:49). One northbound data platform and `n` walled-off automation platforms communicate with Cosmos DB over private endpoints — "no new firewall flows had to be given. No new uh um security reviews had to be done." (13:27–13:37).

### Implementation details: Cosmos DB and Nautobot SSoT

- Did **not** build a custom sync engine: used Nautobot SSoT with DiffSync underneath to load both sides, diff them, and reconcile (13:39–13:54, 28:28–29:17).
- Leveraging an already-approved platform (Azure Cosmos DB via private endpoint) "probably saved tens, hundreds of hours uh and of delays." (14:08–14:13).
- **Partition key design** (to avoid expensive cross-partition scans billed in request units, 15:56–16:05):
  - Primary partition key: Nautobot instance name (14:45–14:53).
  - Secondary (hierarchical/nested) partition key: Django `content_type` (14:56–15:10).
  - `data` key holds attribute-level object details (15:31–15:37).
- Three problems that consumed most of the budget (16:23–16:54):
  1. **Ownership**: rule of thumb is "if you create it, you own it." (17:04–17:07) — data platform owns global reference models (location types, manufacturers, prefixes), automation platforms own local models (devices, interfaces, racks) (17:15–17:50). Enforced at the **full object level**, not per field (30:19–30:38).
     - *Greenfield planning exception*: a new data center needs planned racks before its automation platform exists (18:24–18:56). Handled with **temporary ownership**: while status is `planned`, the data platform may create the object; once the automation platform comes online and publishes it, the adapter sees the reverse direction and flips the instance name in the JSON document, after which normal ownership rules resume (19:03–20:30).
     - *Uniqueness*: duplicate names like `rack 01` across data centers are resolved by requiring location on objects so uniqueness is `rack` + `location` (20:35–21:39).
  2. **Idempotency**: "the most boring feature in the whole system, but it is the most important." (21:55–21:57). Inherited natively from DiffSync/SSoT rather than rebuilt (22:00–22:19).
  3. **Delete propagation** ("the scariest part of the whole system", 22:39): if Cosmos DB blips for 30 seconds and returns empty data, DiffSync must not interpret thousands of missing remote objects as deletes (22:42–23:20).
     - Cosmos change feed does not monitor deletes by default (23:25–23:33).
     - Solved with **explicit soft deletes**: every synced document carries a `deleted` key defaulting to `false`; on deletion, the owning instance sets it to `true` on the next sync (23:54–24:37).
     - Core lesson: "when you're building a sync, empty is not the same as deleted." / "we stopped inferring deletes and we made them explicit." (24:51–25:00).

### Takeaways and Q&A

- Three closing rules:
  1. "pay in complexity, not exceptions." (25:14–25:16) — exceptions just shift complexity to someone else (25:24–25:30).
  2. "know your budget." (25:34) — meaning operational support budget, not just money (25:37–25:56).
  3. "own what you need to own." (26:00–26:02) — resist building a custom sync engine with AI when SSoT already exists; add only the missing delta (26:05–26:30).
- **Soft-delete TTL**: currently uses Cosmos DB's native default TTL (described in Q&A as "three months, 180 days") with no closed-loop confirmation that all downstream consumers have deleted the object yet (27:13–27:46).
- **AI usage**: more comfortable using AI for implementation/brainstorming intermediate data stores than for architecture/security judgment ("that's the value I think that as a as an individual contributor that I bring to the table that AI can't supplant.", 29:34–30:17).
- **What's next**: not building more features, but "operationalizing, building process, you know, gaining momentum." (31:37–31:44).

## Where It Stops

- Does not share the SSoT adapter code, JSON schema, or Cosmos DB configuration.
- Does not address per-field ownership (acknowledged in Q&A as a future offline discussion that might avoid flipping rack ownership, 30:19–30:54).
- Does not yet have closed-loop garbage collection for soft-deleted documents; relies on Cosmos DB's default TTL (27:13–27:46).
- Does not quantify sync intervals, object counts, Cosmos DB RU consumption, or actual cost.

## Claims to Verify

- "Cosmos by itself has its own native TTL for deletes. ... Right now it's set the default, which I think is three months, 180 days." (27:21–27:31) — speaker conflates 3 months (~90 days) and 180 days, and Azure Cosmos DB TTL behavior should be verified against current docs.
- Estimate that using an already-approved store "probably saved tens, hundreds of hours" of security/firewall delays (14:08–14:13).
- Cosmos DB change feed "by default, it doesn't monitor deletes" (23:25–23:33) — verify current Cosmos DB change feed modes (all versions and deletes vs. latest version).

## Related in This Repo

- [AutoCon 6 Overview](overview.md) — Playlist index and cross-cutting themes across all 21 AutoCon 6 talks.
- [Links](../links.md) — Network automation bookmarks and references.

## Transcription Notes

Auto-generated YouTube captions contain several phonetic errors; quotes above are left as transcribed: "Jeff Cayla" for Jeff Kala (1:27), "Rback" for RBAC (3:30), "DCN" for DCIM (3:39), "an Autobot" / "Nanobot" / "notbot" / "not a bot" / "Natobot" / "notabot" for Nautobot (4:19, 13:43, 14:52, 15:13, 21:12, 29:00), "item potency" for idempotency (16:38, 21:48), and "crud" for CRUD (29:17).

## References

- [Video: Joey Coakley & Jeff Kala - Compliance as an Enabling Constraint: Federating Nautobot](https://youtu.be/6G7wMXHIF0o) (AutoCon 6, Network Automation Forum).
- [Verbatim transcript](federating-nautobot-coakley-kala-transcript.txt) — 774 timestamped segments (32:06), unedited.
