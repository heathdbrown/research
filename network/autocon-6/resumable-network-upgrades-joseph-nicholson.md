---
type: note
summary: Joseph Nicholson (NTT DATA / AS2914) on resumable Ansible/AWX network upgrade automation — one ordered phase table, one numeric comparison, checkpoint-after-success, pre-flight state checks, and ServiceNow guardrails.
tags: [network-automation, autocon-6, ansible, awx, network-upgrades, idempotency, checkpointing]
updated: 2026-12-21
---

# From Failure to Recovery: Designing Resumable Network Upgrade Automation — Joseph Nicholson (AutoCon 6)

Talk by Joseph Nicholson (Scale Ops at NTT DATA Global IP Network / AS2914, operating ~250 backbone routers across two vendors and ~75 DWDM devices across two vendors, 19 years at NTT DATA) at AutoCon 6 (Network Automation Forum). Presents a simple, maintainable pattern for making long, stateful Ansible/AWX upgrade playbooks resumable without complex conditional chains or CLI fallbacks. Quotes below are verbatim from the [auto-generated transcript](resumable-network-upgrades-joseph-nicholson-transcript.txt) and cited by video timestamp.

## Key Points

### Problem: stateful upgrades fail into an unknown state

- "device upgrades are long, risky and stateful events." (2:24–2:26).
- When a NETCONF timeout hits during the install phase, "The scariest part here is not necessarily the failure, but the fact that we don't know what state that device is in." (2:55–3:06).
- Standard bad options (3:26–4:45):
  - **Restart from scratch**: risks re-running disruptive phases and wastes maintenance window time.
  - **Finish manually via CLI**: labor-intensive, error-prone, loses audit trail.
  - **Cancel the change**: wasted window, device stays on old version.
- Ansible's built-in `--start-at-task` is CLI-only in practice; in AWX "it's not even exposed in the UI. It's in the API for AWX." (4:23–4:30), forcing operators back to the CLI they migrated away from.
- Root cause: "the playbook has no memory of where it was." (4:45–4:48).

### Core design: "one table, one comparison"

- Models an upgrade as "a named, ordered, gated unit or a phase." (6:33–6:36).
- **Authoritative phase table** ("the legend of the playbook", 6:56–6:58): assigns each phase an ordered integer (e.g., optical upgrades 10–70, router upgrades 110–170; spaced out so new phases can be inserted easily, 7:06–7:34, 30:26–30:55). Adding SROS and EX upgrade playbooks later required just a third section (7:40–7:54).
- **Granular subphases for non-idempotent steps**: cheap/idempotent phases (pre-maintenance snaps, marking circuits) are checkpointed at phase level, while destructive or slow steps (software stage `41`, install `43`, reload wait `44`, FPD/firmware) get granular subphase numbers so operators never repeat a reboot unnecessarily (8:18–10:04, 11:18–11:22).
- **Single YAML comparison in every block**: "There's no resume engine. There's no state machine. There's no restart mode." — just `phase_number >= pointer` ("Name from the table on the left, number from the table on the right. It's one line of YAML readable in 5 seconds.", 10:25–10:38, 11:02–11:32).
- Contrast with nested `if/else` chains, which become unmaintainable the first time the playbook changes (11:37–11:48).

### Runtime behavior and checkpointing

- **Three pointer sources** (12:36–13:55):
  1. **Fresh run**: no checkpoint file exists → start from the beginning.
  2. **Auto resume**: read last completed checkpoint → pointer advances to next uncompleted phase.
  3. **Manual override**: operator picks any phase from an AWX survey dropdown (e.g., to skip around an OS bug during a 2:00–5:00 a.m. local maintenance window, or to jump to the middle of a playbook during testing).
- **Golden rule**: "a checkpoint is written after a phase succeeds, never before." — "simply we record what's what finished, not what started." (13:58–14:48). If a task crashes, resuming re-enters the failed phase (`failed_phase - 1` completed).
- **Checkpoint file stores runtime context too**: not just phase position, but collected data lost from memory on crash — software version, protocol baselines (IS-IS adjacencies, RSVP sessions, LDP neighbor counts for post-upgrade comparison), and ServiceNow ticket metadata (15:18–16:27).
- **File layout (Q&A)**: always named `checkpoint.yaml`, stored on the Ansible controller inside a folder named after the ServiceNow ticket number (27:43–28:36).

### Pre-flight checks and multi-version loops

- **Pre-flight state check**: if Ansible loses connectivity during install/reboot, the router usually keeps going ("the router's not going to stop unless power goes out", 16:49–17:13). On resume, the playbook checks device state; if unreachable, it assumes reboot is in progress and advances the pointer from `43` (install) to `44` (reload wait) — "we'll wait for the router to catch up to the playbook." (17:29–17:45). Learned the hard way after an earlier version tried to reinstall/reboot on top of an active reboot (18:59–19:23).
- **Multi-version upgrade loop**: when jumping v1 → v2 → v3 in one window, finishing firmware updates resets the pointer back to `41` (software stage) to start the next loop iteration (17:50–18:40).

### Guardrails and bugs caught in testing

- **Three guardrails** (19:44–21:27):
  1. **Ticket match**: hard stop if the router is not associated with the ServiceNow ticket's CI field (19:46–20:19).
  2. **Stale checkpoint**: at completion, logs and `checkpoint.yaml` are zipped, attached to the ServiceNow ticket, and deleted from the controller; if a leftover checkpoint indicates work is already done (verified against saved software version), reject the run (20:22–20:56).
  3. **Loop termination**: tracks completed software versions so a multi-step resume knows v1 is done and continues on v2 (21:00–21:27).
- **Bugs caught in testing** (21:31–22:49): an infinite loop during a test run that kept running for 6 hours without a termination check, and duplicate entries in the completed-versions list that blocked the completion check.

### Operator UX and NAF Framework mapping

- Prints a phase banner (name + number) at each phase start and a checkpoint-saved summary with resume instructions at completion/failure (22:55–23:58).
- AWX survey asks only: router hostname, ticket number, and start-from (`auto` default or phase dropdown) (24:00–24:17).
- Maps the pattern onto the Network Automation Forum (NAF) framework (checked with "Mr. Grundman", 24:22–26:01):
  - **Orchestrator**: phases, gates, checkpoints, resume.
  - **Executor**: Ansible + atomic idempotent tasks.
  - **Collector**: pre-flight checks, pre/post-maintenance snapshots.
  - **Observability**: baseline vs. post-upgrade protocol counts.
  - **Presentation**: AWX survey, banners, ServiceNow work notes/diffs.
  - **Intent**: target version + ticket router scope.

### Q&A notes

- Chose AWX because "AWX is free" to prove orchestration concepts, though he writes more Python than Ansible (has a 100k-line Python repo) and wants a general orchestrator beyond Ansible (29:07–29:49).
- Did not evaluate `set_stats` / AWX artifacts (29:50–30:05).
- On avoiding AI slop in his slides: uses AI for coding and bouncing ideas, but after using all-AI-generated slides at AutoCon 5 in Munich ("and it was terrible and I feel really bad and ashamed for it"), deliberately avoided AI-generated slides at AutoCon 6 (31:09–32:45).

## Where It Stops

- The companion GitHub demo repo (URL shown via QR code, not spoken aloud) intentionally omits the production router upgrade steps — it provides a runnable toy playbook that fails and resumes to show the checkpoint mechanism (27:00–27:30).
- Does not address HA/clustered AWX controller storage where a local controller folder would not survive failover or multi-node execution.
- Assumes `checkpoint.yaml` lives in a folder named solely after the ticket number (28:12–28:16), which could collide if one ticket covers multiple routers simultaneously unless keyed per router.

## Claims to Verify

These are stated during the talk and recorded here as claimed, not independently verified:

- NTT DATA scale: "~200,000 employees" (1:23–1:25), AS2914 operating "~250 backbone routers" and "~75" DWDM devices across two vendors each (1:41–2:14).
- Companion GitHub repo availability and runnable demo contents (27:00–27:30).
- Whether AWX still lacks `--start-at-task` in the UI (4:28–4:30) and whether `set_stats`/artifacts are preferable alternatives (29:50–29:57).
- Personal repo size of "100,000 lines of Python" (29:36–29:38).

## Related in This Repo

- [AutoCon 6 Overview](overview.md) — Playlist index and cross-cutting themes across all AutoCon 6 talks.
- [Links](../links.md) — Networking automation bookmarks.

## Transcription Notes

Auto-generated YouTube captions contain several phonetic errors; quotes above are left as transcribed: "host maintenance" for post-maintenance (2:36), "install face" for install phase (2:54), "item potent" / "item potency" for idempotent / idempotency (8:33, 9:40, 9:51), "started tasks" for start-at-task (11:52), "track customer traffic" for customer traffic (16:08), "Still checkpoint" for stale checkpoint (20:22), "NaF framework" for NAF framework (24:27), "re-zoom" for resume (26:44), and "net framework" for NAF framework (28:40).

## References

- [Video: Joseph Nicholson - From Failure to Recovery: Designing Resumable Network Upgrade Automation](https://youtu.be/I-SMihB28e0) (Network Automation Forum / AutoCon 6).
- [Verbatim transcript](resumable-network-upgrades-joseph-nicholson-transcript.txt) — 852 timestamped segments (32:54), unedited.
