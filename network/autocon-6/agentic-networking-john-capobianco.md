---
type: note
summary: John Capobianco on agentic networking — Ralph Wiggum loops, spec-driven development, loop/graph engineering, and NetClaw's federated 176-MCP architecture.
tags: [network-automation, ai-agents, netclaw, mcp, ralph-loop, spec-driven-development, ncfed]
updated: 2026-12-21
---

# Agentic Networking Is Here — John Capobianco (Network Automation Forum)

Talk by John Capobianco (Head of AI and DevRel at Itential; creator of NetClaw and Merlin) at Network Automation Forum, covering two halves: **how he builds** (loops, specs, and context management) and **what he built** (NetClaw and its federation protocol). Quotes below are verbatim from the [auto-generated transcript](agentic-networking-john-capobianco-transcript.txt) and cited by video timestamp.

## Key Points

### Framing: "meat tokens," taste, and not writing code

- Uses "meat tokens" to frame human communication alongside LLM tokens: "a token is a unit of intelligence." (1:15) and "Think of these machines as token generators." (1:35–1:39).
- Builds asynchronously ("AFK coding, away from keyboard coding", 2:07–2:11), claiming "Not a single keystroke since February." (5:23–5:25) and "I'm cranking out a thousand times more code than I ever did." (5:27–5:29).
- Contrasts that with his pre-AI project Merlin: "550 human hours." (5:39–5:41), "88,000 lines of code." (5:48), and "30 stars. Nobody cares. Complete waste of my time." (5:55–5:58).
- Plays a Rick Rubin clip to answer what engineers are paid for now: "No. I have no technical ability." / "The confidence that I have in my taste and my ability to express what I feel." (4:36–4:46).
- "I don't even know what language the agents are writing the code in, nor should I. I don't care." (6:00–6:04).

### Shift in model capabilities

- Highlights five changes from a year prior: 1M-token input context ("a library's worth of books in one context window", 6:26–6:32), hours/days of looping (6:32–6:37), parallel agents ("seven, eight agents collaborating doing my work right now", 7:09–7:13), adaptive thinking, and open-weight models catching up to foundational level (7:15–7:26).
- Compares ChatGPT 3.5 (4,096 input / 2,048 output tokens) to feeding "3,000 routers worth of syslog in one context window 4 years later." (6:43–7:02).
- Advises younger engineers that the foundation has shifted: "RAG, MCP, agent to agent harnesses and loops and specs, the new foundations that that young generation are going to learn and do better than we ever did by hand." (7:50–8:00).

### Ralph Wiggum loops and filesystem state

- Philosophy borrowed from networking reliability: "it's better to fail predictably than to succeed unpredicatably." (10:57–11:02).
- Defines a Ralph Wiggum loop as "Brute force persistence with fresh context every time." (11:10–11:15) — a bash `while` loop whose prompt Markdown file lives on disk rather than in memory.
- Core rule: "Fresh context every loop. State lives on disk. One task for iteration." (12:36–12:38), with "back pressure from tests" (12:46).
- Per-iteration cycle: "Read, pick, implement, verify, testing, record, exit, leaving behind markdown files, an implementation plan, source and test results." (13:13–13:23), operating in alternating planning and building modes (13:33–13:36).
- **Guardrails** (analogous to avoiding L2 broadcast storms and L3 loops): "50 loops. Give it a boundary. Don't use time." (14:41–14:50), because LLMs do not inherently know wall-clock time. Pair iteration caps with completion promises and sandboxing (15:09–15:13).
- Cost reference: roughly \$10.42/hour on Sonnet 4.5, dropping to "\$3 or \$2 or \$1 an hour" (15:21–15:30). Notes `/loop` is now built into coding harnesses (16:00–16:05).
- **Networking loop stack**: syntax linter, Batfish, PyATS, pre/post diff, and a virtual twin (CML, Containerlab, GNS3, or EVE-NG): "Loop until it works." (16:09–16:39).
- NetClaw itself started as "three Ralph missions" totaling "75 iterations over six days" (16:48–17:01), wrapped around a PyATS MCP.

### Spec-driven development, loop engineering, and graph engineering

- Adopted spec-driven development (Spec Kit) after talking with Chris Wade in March: "Code was always ruler. Now it's the specs." (18:48–18:51). Starts with a constitution, then slash commands; specs are committed openly in the repo (e.g., `spec five batfish`, 18:35–18:42).
- Itential's Builder Skills run a feasibility check (tools, permissions, environment) before building an agent (19:20–19:38).
- **Key synthesis**: Spec Kit's `/tasks` emits a `tasks.md`, and a Ralph loop runs one task per fresh context window to avoid context rot ("by the time it hits task 30, starting to rot", 20:30–20:33; "100 loops, each task gets its own context window", 20:44–20:47).
- **Loop engineering**: "stop writing prompts" — "Start using intent specs" (21:08–21:26). Warns about cost, runaway loops, and stalled permissions (e.g., waiting 4 hours on a missing NetBox key, 21:41–21:54).
- **Graph engineering**: models multi-agent orchestration as a Clos spine-leaf topology — a strong reasoning model at the spine (orchestrator) delegating to task-appropriate leaf models (21:57–22:20).
- Summarizes the stack as "agentic operations, not VibeOps" (transcript: "a Gentic operations, not VibeOps", 22:38–22:39).

### NetClaw architecture and capabilities

- Released three weeks after OpenClaw (January 30 to February 19, 9:11–9:17). Design: bring your own model, BYO MCPs ("Plug them in like USB keys"), and BYO skills ("a layer above your MCPs", 23:46–23:55).
- Three-tier architecture (front end, processing tier, back end) with firewalling, permissions, and boundaries between tiers (23:56–24:24). Exposes only the front end.
- **Scale**: cites 176 MCP servers (23:31, 27:59), plus skills, RAG, virtual labs/digital twins, 2D/3D mind maps, and Blender/Unreal Engine 3D network visualization (32:29–33:10).
- **Omnichannel front ends**: web, phone via Twilio (24:36–24:43), a Zoom listener that pulls BGP info during meetings (33:30–33:44), NetClaw Mobile on the Apple App Store written in Dart and Swift (33:12–33:27), and a VS Code extension (34:23–34:32).
- **Control-plane peering**: beyond SSH/API scraping, claims the agent can peer directly with BGP, OSPF, spanning tree, EIGRP, and IS-IS after reading an RFC MCP to inspect the RIB, forwarding table, and neighbors (17:34–17:58).
- **OpenClaw vs. Hermes**: offers a choice at install time. Hermes adds recursive self-improvement (RSI), writing notes and new skills to disk based on tasks it encounters (25:45–26:22).
- **Three security rings**: Nvidia OpenShell (sandboxing/firewall), Cisco DefenseClaw (IPS/IDS for MCP and skill traffic, checking for poisoning or leaked secrets), and 12 non-negotiable core rules (26:28–26:53).
- **MCP → Skills prediction**: "It's going to roll up under skills. And ultimately, you won't be able to call an MCP tool unless it's guided by a skill." (27:34–27:43).

### Breaking up the monolith: NC Fed (NetClaw Federation Protocol)

- Lobster analogy: lobsters grow until molting costs too much energy and they sink and drown — NetClaw hit the same limit as a monolith, picking the wrong tools (28:26–28:58).
- Built **NC Fed**, an Internet-Draft (not an RFC) inspired by BGP (`iBGP` / `eBGP`) (29:03–29:45).
- Internally splits behind a border agent into smaller NetClaws (a "risk," the collective noun for lobsters, 29:49–30:04), each with its own `.env` so compromising the border exposes no backend credentials (30:17–30:22).
- Externally federates over a TLS 1.3 encrypted tunnel; demonstrated a three-peer mesh across Quebec, Florida, and Ohio with co-maintainers recreating a CML lab agent-to-agent over the internet (30:24–31:21).

### Token optimization and industry participation

- **Graph Compact Format** (by contributor Dana Blackwell): cited as using 83% fewer tokens with caching mechanisms (31:24–31:42).
- **Jev decision-making model**: framed as "the Spock to Kirk or the Data to Picard" — zero output tokens, cited at \$45 per billion input tokens — handling routing/decisions for the reasoning agent (33:54–34:19).
- Names Itential as patron (no control over the project) and cites participation from Check Point, IP Fabric, Forward Networks, and Lantronix (31:45–32:21).
- Closes with a second Rick Rubin clip comparing vibe coding to punk rock democratizing music (35:07–35:49) and thanks the community for raising \$20,000 for a late friend's family (35:55–36:31).

## Where It Stops

- This is a fast-moving conference talk ("I'm going to be moving very fast and there's a lot of slides", 1:04–1:05), not an architecture specification or tutorial. Several slides (the 12 non-negotiable rules, Spec Kit workflow steps, skill/MCP catalogs, and file layouts) are shown visually without being read aloud.
- Does not cover operational trade-offs of never reading generated code ("nor should I. I don't care", 6:02–6:04) beyond the testing/validation stack (Batfish, PyATS, sandboxing, DefenseClaw).
- Zoom listening and autonomous peering are presented as capabilities/demos without governance, RBAC, or production rollout guidance ("I don't care what HR is going to do with this", 33:47–33:49).

## Claims to Verify

These are stated during the talk and recorded here as claimed, not independently verified:

- OpenClaw reaching "150,000 stars in two months" and receiving an Anthropic cease-and-desist (8:59–9:08).
- Hermes delivering "approximately 60% better" performance after 6 months via recursive self-improvement (25:58–26:05).
- Graph Compact Format achieving "83% less tokens" (31:34–31:36).
- Jev pricing of "\$45 for a billion input tokens" with zero output tokens (33:58–34:06).
- NC Fed Internet-Draft status and TLS 1.3 packet captures in the NetClaw repo (29:14–29:21, 30:26–30:39).
- NetClaw Mobile availability on the Apple App Store and VS Code extension availability (33:12–33:27, 34:23–34:32).
- NetClaw's exact count of 176 MCP servers (23:31, 27:59).
- Historical FAA outage attributed as "my guess" to a "cascading layer three loop" (14:30–14:35).

## Related in This Repo

- [AutoCon 6 Overview](overview.md) — Playlist index and cross-cutting themes across all 21 AutoCon 6 talks.
- [Interpretable Context Methodology](../../ai/interpretable-context-methodology.md) — Same core idea as Ralph loops + `tasks.md`: keep state on disk in Markdown, scope each iteration to a fresh, small context window, and let local scripts/tests enforce back pressure.
- [Links](../links.md) — Networking automation bookmarks.

## Transcription Notes

Auto-generated YouTube captions contain several phonetic errors; quotes above are left as transcribed: "slash kit specify" for Spec Kit `/specify` (0:41), "net client CP" / "Netcla" / "net claw" for NetClaw (0:49, 3:33, 27:01), "Ralfy Wigum" / "Wiggum loops" for Ralph Wiggum loops (10:05, 10:09), "unpredicatably" (11:02), "PiTS" for PyATS (16:12), "I maybe G" for EVE-NG (16:21), "Sonata 45" for Sonnet 4.5 (15:21), "10:42 an hour" for \$10.42/hour (15:21), "Ragn" for RAG (22:26), "a Gentic" for agentic (22:35), "close spine leaf" for Clos spine-leaf (22:12), "Telio" for Twilio (24:36), ".nv" for `.env` (30:19), "risk" for the collective noun *rsk*/*risk* (transcript spells it "risk", 30:00), "Tune" for TOON (31:25), "forward" for Forward Networks (32:13), "web coding" for vibe coding (35:45), and "Jensen Wong" for Jensen Huang (9:22).

## References

- [Video: John Capobianco - Agentic Networking is Here: Introducing the Tools and Techniques for Success](https://youtu.be/d-AR266-O6M) (Network Automation Forum).
- [Verbatim transcript](agentic-networking-john-capobianco-transcript.txt) — 922 timestamped segments (36:35), unedited.
