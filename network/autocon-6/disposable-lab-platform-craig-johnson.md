---
type: note
summary: Craig Johnson (Forward Networks) on building Skyforge, a declarative Kubernetes-based disposable lab platform using Talos Linux, KNE, Netlab, Infrahub-style schemas, and Scrapli.
tags: [network-automation, autocon-6, lab-automation, kubernetes, kne, netlab, talos, scrapli, infrahub]
updated: 2026-12-21
---

# Craig Johnson — What Building a Disposable Network Lab Platform Taught Me About Real Automation

Talk at AutoCon 6 (Network Automation Forum) by Craig Johnson (Forward Networks) on **Skyforge**, a shared, disposable, declarative network lab and change-validation platform built for 40–50+ sales engineers, and the architectural lessons learned along the way. Quotes below are verbatim from the [auto-generated transcript](disposable-lab-platform-craig-johnson-transcript.txt) and cited by video timestamp.

## Key Points

### Problem: sharing reproducible labs across 40–50 engineers

- Individual Containerlab setups work well, but sharing, duplicating, modifying (e.g., swapping Cisco for Juniper), or scaling across multiple hosts for 40–50 technical staff "became really, really hard." (0:54–2:33).
- Built **Skyforge** (named after Skyrim, 4:22–4:30) to be disposable, shareable, reproducible, and a safe place to train on new tech (edge, SASE, SRv6) without every engineer building topologies from scratch (2:56–4:15).
- Core thesis: "if you need something reliable, you need a place to break it first." (4:52–4:55), supporting full pre/post/predict closed-loop change validation (4:57–5:51).

### Infrastructure stack

- **Talos Linux** (Kubernetes OS): API-only, no CLI, fully declarative; replaced manually built Ubuntu + Kubernetes hosts (6:01–6:36, 13:17–14:41).
- **KNE (Kubernetes Network Emulation)**: Google-created project for native Kubernetes network emulation using pods and KubeVirt VMs stitched with VXLAN tunnels or veth pairs (6:41–7:20).
- **Why not Clabernetes (Containerlab on Kubernetes)**: tried it first, but Docker-in-Docker-in-Kubernetes (plus VMs) created "nested three layers deep" overhead and "a really, really bad performance problem" at scale (11:47–12:34).
- **GitOps**: self-hosted **Forgejo** + **Flux** for declarative deployment of cluster services including NetBox, Nautobot, Infrahub, Neo4j, Infoblox, and Rapid7 (7:34–8:01, 15:06–15:18, 15:33–16:00).
- **Netlab** (executor): YAML topology intent that generates day-zero vendor configs; swapping Arista for Juniper is "one line in the YAML file." (8:02–9:07). Johnson wrote a custom Netlab provider for KNE (9:14–9:26).
- **Collection & observability**: Forward Networks digital twin for config/state plus **Skyport** for NetFlow/sFlow/IPFIX/syslog, Prometheus, Grafana, Loki, and OTG traffic generation (9:29–10:15, 24:34–25:36).
- **Control plane & presentation**: Go backend built on the **Encore** framework (with pub/sub and built-in MCP server), exposing **three interfaces** from typed APIs: Web UI (most users), CLI (agent-friendly), and MCP server (10:17–11:44, 16:53–17:54). About 20% of users use API/MCP and move "much, much faster" (19:03–19:29).
- **SSO**: **Authentik** as a SAML/Okta gateway proxying auth to NetBox, Nautobot, and other lab pods (17:54–18:26).

### Declarative configs and the missing policy language

- Core rule: "Configurations are output, not input." (23:09–23:16). Raw configs are fast to hack in imperatively but create drift and unrepeatable "special snowflakes" (14:01–14:09, 24:01–24:32).
- Netlab handles topology intent, so Johnson needed a middle-layer declarative language for **change intent** that renders both device configs and Forward intent checks ("created once, rendered several times.", 21:14–21:16).
- Borrowed **Infrahub's** public schema (with custom extensions) as that YAML middleware layer, while letting engineers express intent in plain English for an AI engine to translate (19:53–21:53, 22:43–23:03).
- Calls out a broader industry gap: "There's not really a good standard for this." (21:22–21:24) and argues for adopting a shared, vendor-agnostic policy language rather than inventing another standard (34:08–34:23).

### Pitfalls and real-world lessons

- **Multi-user GitOps gates**: pushing updates multiple times a day worked until Europe/APAC engineers started using the cluster overnight. Added deployment gates checking whether anyone logged in within the past 20 minutes or has running labs before Flux rolls out changes (14:48–16:49).
- **Up pod ≠ working lab**: containers can report healthy while SSH fails, passwords are wrong, configs fail to render, or links do not pass traffic (25:40–26:10, 27:02–27:17).
  - Example 1: four layers of MPLS labels clobbered a 1500-byte MTU across VXLAN links (26:24–26:35).
  - Example 2: VXLAN links came up, but LLDP did not traverse them, breaking link discovery (26:35–26:45).
- **Inconsistent vendor commit/rollback**: uses **Scrapli** (noting v2 unifies Python/Go bindings, SSH-only; Terraform/SDKs for cloud/API) to push configs, but not all vendors support native commit/rollback — requiring full config replace fallback and orchestrator-level state tracking (28:30–30:03, 10:39–35:35).
- **Timer-armed change validation**: changes are pushed with a 5-minute timer; if Forward (or an equivalent like Batfish) intent checks fail, the change reverts. Git PRs serve as the approval gate, though ServiceNow, Nautobot, or NetBox could be swapped in (30:30–31:09, 33:03–33:34).
- Notes that the open-source repo strips out Forward-specific integrations so others can substitute Batfish or their own tooling (31:00–31:09).

## Where It Stops

- Skyforge repo URL and exact patch details are referenced as posted in the conference Slack/chat rather than stated aloud (2:42–2:48, 26:50–26:59).
- Acknowledges that starting on Kubernetes is overkill for a few labs: "using Kubernetes, not the best idea, especially at scale. If I only had a few labs, that would have been fine" (12:49–12:57).
- Forward-specific verification integrations are removed from the public repo (31:00–31:09).
- Does not share hardware specs, cluster sizing, or cost of the bare-metal Talos nodes.

## Claims to Verify

- Clabernetes performance issues from "nested three layers deep" Docker-in-Docker inside Kubernetes (12:11–12:34) — check current Clabernetes architecture/modes.
- Scrapli "2.x completely unifies, so it's just got a binding for Python or Golang" (35:09–35:15) — note speaker's slip at 34:51 ("biased against Go", meaning biased *toward* Go).
- Infrahub schema reuse and extensions required for change-intent checks (20:18–21:53).
- KNE support for LLDP and MTU handling over VXLAN tunnels (26:24–26:45).

## Related in This Repo

- [AutoCon 6 Overview](overview.md) — Playlist index and cross-cutting themes across all 21 AutoCon 6 talks.
- [Links](../links.md) — Network automation bookmarks and references.

## Transcription Notes

Auto-generated YouTube captions contain several phonetic errors; quotes above are left as transcribed: "Exia" for Ixia/Keysight (6:53), "Even G" / "EVNG" for EVE-NG (2:17, 22:44), "Sassy" for SASE (3:37), "NaaS framework" likely for NAF's framework (7:24, 7:28), "Oncore" for Encore (10:31, 10:47), "gooey" for GUI (10:57, 22:43), "Kube cuddle" / "cube cuddle" for `kubectl` (14:39, 15:48), "Authentic" for Authentik (17:59, 18:09), "Octa" for Okta (18:01), "netlaw" for NetFlow (24:56), "Scrappy" for Scrapli (28:35, 29:27), "insane intent framework" likely for NQE / intent framework (31:21), and "biased against Go" (speaker slip for biased toward Go, 34:51).

## References

- [Video: Craig Johnson - What Building a Disposable Network Lab Platform Taught Me About Real Automation](https://youtu.be/2QBxtQETEfI) (AutoCon 6, Network Automation Forum).
- [Verbatim transcript](disposable-lab-platform-craig-johnson-transcript.txt) — 1067 timestamped segments (35:44), unedited.
