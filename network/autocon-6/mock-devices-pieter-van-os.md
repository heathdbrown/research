---
type: note
summary: Pieter van Os on Mockit, an open-source containerized network device simulator with 180 Netmiko-based drivers, fault injection, 20k-device scale testing, optional LLM fallback, and honeypot mode.
tags: [network-automation, autocon-6, mockit, testing, simulation, netmiko, ssh, honeypot]
updated: 2026-12-21
---

# Pieter van Os — Test Before You Touch the Network: Reproducing Real Device Behavior w/ Mock Devices

Talk at AutoCon 6 (Network Automation Forum) by Pieter van Os (Netherlands) on **Mockit**, an open-source containerized simulator that reproduces network device CLI, NETCONF, SNMP, syslog, and vendor API behavior without a data plane or heavyweight VM images. Quotes below are verbatim from the [auto-generated transcript](mock-devices-pieter-van-os-transcript.txt) and cited by video timestamp.

## Key Points

### Origin and core design

- Started from a developer's question on a beach trip in northern Italy: "isn't a network device just uh yeah, a terminal where you replay commands with a database and a backend?" (0:21–0:39).
- Built to solve regression testing without owning hardware from every vendor — e.g., verifying scripts still work after vendor OS updates or Netmiko/Scrapli upgrades (1:35–2:15).
- "there is no backplane, there is no deep logic. It's literally a simulator." (3:21–3:24).
- Supported protocols: SSH, Telnet, NETCONF, SNMP, and recently added syslog (plus SNMP traps/utilization triggers) (2:41–3:10).
- Reverse-engineered the Netmiko library by hand to create **180 drivers**, each organized into a folder with SSH/Telnet clauses and prompt terminators, NETCONF configs, a script engine, and command output template files (3:28–4:53).
- Initial command outputs were seeded from **Network to Code's TextFSM (`ntc-templates`) test folder** (15:44–16:20).
- **Scriptable CRUD engine**: drivers can optionally execute custom scripts backed by database tables (e.g., adding, reading, updating, and deleting VLANs on a simulated Cisco IOS device) so CI/CD tests can verify state changes rather than just static replay (4:56–6:01, 22:29–23:14).

### Fault injection and real-world failure reproduction

- Motivated by real production issues — a poor VPN connection from northern France and a Juniper box whose CPU hit 100% and froze its SSH daemon for ~30 minutes (6:16–7:29).
- Configurable via container environment variables (`docker-compose`):
  - **`logging_retry` (login retry)**: reject the first `N` login attempts before accepting (6:59–7:31, 8:46–8:56).
  - **`logging_delay` (auth/login delay)**: simulate slow prompt arrival across WAN/regional collectors (7:32–7:53, 8:46–8:51).
  - **`device_delay` (command timeout/delay)**: simulate slow outputs such as large `show ip route` tables (7:53–8:02, 8:56–9:03).
  - **SSH cipher control**: explicitly accept or deny legacy ciphers to test OpenSSH/Paramiko compatibility with older hardware (8:04–8:30).

### Scale and volume testing

- To prove software worked against **20,000+ devices**, used Claude Code to spin up 20,000 mock devices with variable delays while monitoring with Beszel: "it didn't even take 10 gigabytes of memory and it took like 10% CPU." (9:07–9:53).
- Multiple devices can be simulated per container by assigning multiple IPs (e.g., 100 Cisco devices in one container) (23:51–24:02).
- **Large-output generator (`tools` folder)**: generates synthetic template files for huge routing tables (motivated by a 3-million-route table), VRFs, and ARP tables to load-test parsers and collectors — framed as "a spirant for your applications like test the application before you deploy or buy." (10:07–11:28).
- Used internally to test every **Netmiko update** by spinning up 180 containers to catch regressions before upgrading (25:37–26:17).

### Optional AI brain with response caching

- Optional LLM mode (via env var, supporting OpenAI, Claude, or small local models like LM Studio) generates plausible vendor-specific CLI and SNMP outputs for uncached commands (11:32–13:59).
- Recently added **response caching**: newly generated LLM outputs are saved to disk as templates, building up a static collection over time and keeping public sandbox spend to roughly "\$10 a month" (14:00–14:21, 373–376 / 13:43–13:48).
- Demo showed the LLM recognizing exact invalid-command marker placement (`^` position) rather than flagging from column 0 (15:23–15:42).

### Honeypot mode for shadow IT discovery

- Sparked by a bank solution architect asking if a fake device could capture service-account credentials from automation tools (16:23–16:52).
- Honeypot mode **accepts any username/password** and logs source IP, date, credentials, and typed commands (17:02–19:24).
- Positioned practically as **shadow IT discovery**: detecting forgotten scripts, servers, and automation tools still connecting to network devices after staff leave (17:30–18:12).
- Plans to add an option to mask/hide captured credentials for safer production use (17:19–17:29).

### Recent additions and roadmap (Q&A)

- **Vendor API simulation** (recently added, with auth and pagination): Meraki, Aruba Central / Next Central, UniFi API / UniFi Cloud, and Juniper Mist — drop in JSON files to simulate responses (26:33–27:22).
- **RESTCONF / gNMI**: not yet implemented; noted that syslog took only a day with AI vs. ~a week manually (26:58 / 25:10–25:32).
- **File storage / OS upgrade testing**: planned next to test image transfers and OS upgrade scripts (24:07–24:22).
- **Config sanitization**: no built-in sanitizer; speaker currently uses AI to scrub sensitive IPs/MACs and manually reviews before committing (27:39–28:11).

## Where It Stops

- **No backplane / control plane**: cannot emulate BGP, OSPF, forwarding, or real multi-hop topology behavior (3:21–3:24, 24:02–24:07).
- Hosted on GitLab, but the exact repository URL is not read aloud in the transcript (20:42–20:56).
- Vendor API simulation was recently added and "I still have to test it" personally (26:37–26:42).
- Honeypot mode logs plaintext usernames and passwords without redaction yet (17:19–17:29, 18:53–19:24) and does not yet store command outputs (19:08–19:11).
- No built-in config sanitization workflow (27:39–28:11).

## Claims to Verify

- Exact GitLab repository URL and open-source license for Mockit (20:42–20:56).
- Resource usage for 20,000 simulated devices: "< 10 GB RAM and ~10% CPU" (9:43–9:48) — depends on active connection concurrency, hardware, and whether devices share containers via multiple IPs.
- Public sandbox LLM cost of "\$10 a month" (13:43–13:48).
- Support status of all 180 Netmiko-derived drivers and newly added cloud/controller APIs (Meraki, Aruba Central, UniFi, Juniper Mist) (3:34, 26:44–26:57).

## Related in This Repo

- [AutoCon 6 Overview](overview.md) — Playlist index and cross-cutting themes across all 21 AutoCon 6 talks.
- [Links](../links.md) — Network automation bookmarks and references.

## Transcription Notes

Auto-generated YouTube captions contain several phonetic errors; quotes above are left as transcribed: "Peter" for Pieter van Os (0:46), "defender" for the vendor (1:57), "cloud code" for Claude Code (9:25), "Bezel" for Beszel (9:38, 9:41), "spirant" for Spirent (11:24), "LLM Studio" for LM Studio (13:16), "text of a zam database" for TextFSM database (15:56), and "Cisco iOS" for Cisco IOS (11:57).

## References

- [Video: Pieter van Os - Test Before You Touch the Network: Reproducing Real Device Behavior w/ Mock Devices](https://youtu.be/9J9REqJjLjg) (AutoCon 6, Network Automation Forum).
- [Verbatim transcript](mock-devices-pieter-van-os-transcript.txt) — 781 timestamped segments (28:20), unedited.
