---
type: note
summary: Senad Palislamovic (Nvidia IT) on a 12-month journey from Salt scripts to Dale, SKU-driven agentic Jira intake, hierarchical memory/skills, knowledge graphs, and Hal/Maverick outage triage.
tags: [network-automation, autocon-6, ai-agents, nautobot, knowledge-graph, salt, temporal, nvidia]
updated: 2026-12-21
---

# Senad Palislamovic — Network Automation Agentified: Self-serving Network Deployments using AI Agents

Talk at AutoCon 6 (Network Automation Forum) by Senad Palislamovic (head of Global IT networking org at Nvidia, covering internal R&D data centers and offices — not customer-facing infrastructure) walking through his team's 12-month evolution toward standardized, agent-assisted network deployments and outage triage. Quotes below are verbatim from the [auto-generated transcript](network-automation-agentified-senad-palislamovic-transcript.txt) and cited by video timestamp.

## Key Points

### Starting point, scale, and automation order

- "Nowadays everything is just tools and skills and then life is easy, so we all should be doing it." (0:51–0:56), contrasting with a year earlier when teams had to study embeddings and RAG directly (0:35–0:50).
- Internal environment: mostly Cumulus switches, Nautobot as source of truth, and Salt pipelines for deployment (1:27–2:10).
- What was missing: no design/intent authority (distinguishing **network application intent** from **config intent**), no intent/drift validation, inconsistent multi-vendor pipelines (Cumulus vs. Arista), and CVAS/CVP not writing back to the source of truth (2:25–3:14).
- Delivery scope with limited headcount: 5 POPs, 40+ SD-WAN sites, two major offices (Nvidia Voyager and Endeavor plus a similar build in Israel), and ~450 of internal R&D data center capacity (3:34–4:18).
- Precursor sequence: "pattern recognition, standardization, workflows, and then automation." (4:25–4:29).

### Dale ("deployment automations in the loop") and codified standards

- Built an internal platform called **Dale** (`deployment automations in the loop`, 4:47–4:54) to avoid manual peer/architecture reviews on every change: "I want entire standard codified." (5:16–5:18).
- **Engineering rules** codify tenant-specific topology standards, network design standards (e.g., 2:1 vs. 3:1 oversubscription, uplink counts), and config templates — version-controlled per tenant (e.g., IPP vs. Farm) so deployments can be stamped out (5:22–5:58, 8:21–9:12).
- Workflow store includes:
  - **LCM agent**: discovers a site (e.g., Boston office), checks it against medium/large office standards, and identifies design/software-SKU violations (6:23–7:19).
  - **Chambers**: cross-domain workflows (firewall, switch, Wi-Fi) for partner access to specific servers/apps (7:27–8:01).
  - **DC builds**: physical and P2P topology, VLANs, ASNs, peerings, route maps, and config push (8:02–9:32).
- Why Salt remained in place — invokes Yakov Rekhter's BGP principle: "Reuse what's reusable. Invent only what's necessary." (10:48–10:55). Kept and wrapped the existing Salt pipeline while adding Red Hat AAP/Ansible for Arista (since corporate already paid for AAP support) (11:38–12:32).

### SKU-driven intake and the Network Deployment Agent (NDA)

- Demand arrives via Jira tickets from TPMs, who often submit minimal info to start the SLA clock; open-ended forms failed because users entered gibberish, forcing engineers into up to 2-hour scoping calls (13:01–14:18).
- Built a **SKU methodology** for deployment types — likened to a car mechanic's brake job ("two hour job and there's a skew for that, then it's \$90 per hour, \$180.", 15:30–15:37) — to tag Jira tickets and mine team velocity/capacity data (14:20–15:49).
- **Intake chatbot portal**: personalized menu by requester; backend agent skills enforce ~20 questions per build type and "will actually not create a ticket unless you answer all the questions." (15:58–17:12).
- **NDA (Network Deployment Agent)** fulfillment:
  - Reads the tagged Jira ticket and uses **LLM as a judge**: two pipelines with different LLMs "argue on understanding of the tickets. And after I believe 10 arguments, they reconcile" (19:08–19:26).
  - Invokes **deterministic workflows** in Temporal rather than raw CLI commands ("the agent is not going to go by itself and do a CLI configuration.", 19:35–19:52): calls a predefined Salt state / playbook, pulls Jinja templates via Nautobot, and updates VLANs (19:52–20:11).
  - Currently **human-in-the-loop** (engineer approves from UI), targeting full self-service (~15 minutes, done before the requester finishes chatting) after enough iterations (18:37–18:59, 20:13–20:19).
  - For complex, non-SKU workflows, an agent reflector invokes sub-agents to inspect Nautobot inventory, live topology, and supernets, checks against Dale's engineering rules (e.g., IPP9), and runs post-deploy connectivity/route validation (20:27–22:19). Used by the team for "about six plus months." (21:32–21:34).

### Custom harness, hierarchical memory/skills, and knowledge graphs

- Defines a **harness** as the agent's ecosystem: execution pipeline, allowed data, guardrails, policies, and workflow permissions (22:54–23:25).
- Skipped Claude SDK and Nvidia's internal Nemo harnesses in favor of an internal IT-built harness because of **hierarchical cross-cutting memory and skills** (23:28–25:18).
- Goal: if engineer Bob goes on leave, another engineer inherits all skills and recent memories tagged to a site/tenant (e.g., `IPP9`) and vendor (e.g., Cumulus) "as if it was Bob." (24:16–24:47). Hierarchy is organized by location, service, and work type rather than RBAC, since the whole ~40-engineer team shares access (31:35–32:20).
- Built a **knowledge graph** (mentions Neo4j free tier as an accessible starting point, 27:50–28:12) spanning beyond the network up the OSI stack: switchport -> server -> VM/container/Kubernetes -> application, combined with incident and JSON log data (25:23–27:15).

### Outage triage: Hal and Maverick

- **Hal** (network side) and **Maverick** (application stack) triage outages together (28:34–30:28).
- Hal connects via MCPs to live routers/switches, Nautobot, the knowledge graph server, BigPanda, and logs, using multiple LLMs and memory that learns over time (28:50–29:52).
- Used for at least six months; claims troubleshooting calls dropped "from what used to be maybe one or two hour calls to literally 20 minutes calls." (29:42–30:02).

### Team model (Q&A)

- Combines a software/network-automation team (including contracted Codilime engineers) with network engineers ranging from senior architects (who author engineering rules) to junior deployment engineers (who execute pipelines using those rules) (32:30–33:55).
- "there was not a single piece of code that was put here where the team was not working together." (33:25–33:33).

## Where It Stops

- Slides shown are PRD scrapes rather than clean architecture diagrams ("I did not draw a picture or diagram of this of of the system that we use. I just this is from the PRD.", 4:37–4:45).
- Does not detail how the two-LLM judge reconciliation works technically, how hallucinations or disagreements after 10 rounds are handled, or what criteria move a workflow from human-in-the-loop to self-service.
- Does not disclose token costs, eval metrics, model choices, or code/repos.
- Memory/skills layer has no RBAC separation because it is scoped to one internal team (31:59–32:20).

## Claims to Verify

- Troubleshooting time dropping from "one or two hour calls to literally 20 minutes calls" via Hal after ~6 months of use (29:42–30:02).
- Self-service VLAN/SKU changes completing "in 15 minutes" once human-in-the-loop is removed (18:45–18:59).
- "450 of DC capacity" (3:59–4:01) — unit (e.g., racks, MW, or pods) is omitted or clipped in the transcript.
- "two different pipelines with the different LLMs. They argue on understanding of the tickets. And after I believe 10 arguments, they reconcile" (19:14–19:26).
- "maybe four the engineers" (31:10) — likely "forty engineers."

## Related in This Repo

- [AutoCon 6 Overview](overview.md) — Playlist index and cross-cutting themes across all 21 AutoCon 6 talks.
- [Links](../links.md) — Network automation bookmarks and references.

## Transcription Notes

Auto-generated YouTube captions contain frequent phonetic errors; quotes above are left as transcribed: "Sonad Polyslanguage" for Senad Palislamovic (0:24–0:27), "network to core" for Network to Code (1:45), "notabot" / "autobot" / "not about" for Nautobot (1:49, 20:08, 21:03), "NetBotz" for NetBox (3:04), "LCN" for LCM (6:28), "Verger" for Voyager (16:27), "Yako Rector" for Yakov Rekhter (9:54), "acts, synacts" for ACKs, SYN-ACKs (11:34), "skew" for SKU (15:17, 15:33), "ginger template" for Jinja template (20:08), "soup tonight's" for soup-to-nuts (22:14), "Cubilus" for Cumulus (24:35), "Avic, uh Maverick" for Maverick (28:43), "ITMP logs" for SNMP/syslog/ITSM logs (29:11), "four the engineers" for 40 engineers (31:10), "our back" for RBAC (32:13), and "Codilime" for CodiLime (33:38).

## References

- [Video: Senad Palislamovic - Network Automation Agentified: Self-serving Network Deployments using AI Agents](https://youtu.be/B2uTK1w6LtM) (AutoCon 6, Network Automation Forum).
- [Verbatim transcript](network-automation-agentified-senad-palislamovic-transcript.txt) — 812 timestamped segments (34:03), unedited.
