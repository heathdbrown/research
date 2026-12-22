---
type: note
summary: Maximilian Francis applies the fifth-grade PB&J instruction exercise to network automation — research, plan, modularize with dispatch patterns, and lab-test — illustrated by a 25-step Nautobot OS upgrade workflow.
tags: [network-automation, autocon-6, workflows, nautobot, nornir, dispatch-pattern, modularity, testing]
updated: 2026-12-21
---

# The Peanut Butter & Jelly Method: Transforming Tasks into Automated Workflows — Maximilian Francis (Network Automation Forum)

Lightning talk (10:43) by Maximilian Francis (Senior Network Automation Consultant at Network to Code) using the classic elementary-school PB&J literal-execution exercise to distill a 4-step workflow design method, backed by a real 25-step Nautobot OS upgrade workflow example. Quotes below are verbatim from the [auto-generated transcript](pbj-method-maximilian-francis-transcript.txt) and cited by video timestamp.

## Key Points

### The PB&J analogy: literal execution and blast radius

- Recounts a fifth-grade assignment where the teacher executed PB&J instructions literally with zero inference: "If you neglected to say, please remove the lid from the peanut butter or pull the bread out of the bag, it stayed there." (0:51–1:11).
- Draws the parallel to code: "Machine code does exactly what you tell it and absolutely nothing else. That Python interpreter cannot infer nor assume the intent, no matter how good your doc strings happen to be." (1:26–1:36).
- Networking raises the stakes: "a single mistake can carry a very large blast radius." (1:46–1:51) — e.g., forgetting the `add` keyword when adding a VLAN and leaving a switch with 1 VLAN instead of 4 (1:55–2:06).

### The 4-step method

1. **Research** (2:14–2:52): Gather business requirements and define what success looks like. Audit existing docs to find missing steps — "I can guarantee you if you're at the beginning of this journey, you have a 25-year CLI veteran who has something memorized and he neglected to put it in your confluence." (2:35–2:44). Turn implicit assumptions into explicit statements in code.
2. **Plan** (2:55–3:54):
   - **Fail fast**: detect suboptimal conditions and abort before touching production (2:59–3:07).
   - **Sequence by dependencies** (e.g., port-channel ordering, 3:09–3:22).
   - **Skip redundant work** (e.g., detect if a switch is already on target OS version instead of reloading it, 3:36–3:54).
   - Review the plan with engineering teams before building (3:24–3:35).
3. **Build modularly** (3:57–4:54):
   - Small, independent "LEGO" blocks so steps can be reordered without refactoring a monolith (3:57–4:07, 9:41–9:57).
   - Promote reused code into a shared library (DRY, 4:07–4:22).
   - Use **dispatch patterns** for multi-vendor environments to write one job and scale horizontally without sprawling `if/else` chains (4:23–4:54).
4. **Test relentlessly** (4:58–5:36): Lab-test first (if you lack a lab, "that's where I would suggest asking to spend budget for automation first", 5:04–5:08), convert unexpected errors into handled exceptions, and re-test until "you would run it in your sleep without any worries." (10:00–10:05).

### Real-world example: 25-step Nautobot OS upgrade workflow

- Built a chained end-to-end OS upgrade workflow in **Nautobot** combining existing commercial-app jobs (wrapped in a mixin class) with custom jobs filling gaps (5:42–6:06).
- Defined individual jobs and the full workflow in **YAML** synced into Nautobot, triggered from a single intake job with minimal form inputs (6:09–6:25).
- **Integer weights with gaps**: The ~25 steps are ordered by ascending `weight` with intentional gaps so new steps can be inserted or moved cleanly — e.g., changing the SCP image-copy step's weight from `150` (step 6) to `475` (step 11) in one line and resyncing from Git (6:30–7:14).
- **`is_step_supported` guard**: Uses a `{platform: bool}` mapping (e.g., maintenance mode `True` for Arista EOS, `False` for Cisco IOS XE) to log and early-return inside one shared job rather than maintaining per-vendor jobs (7:17–7:55).
- **Dispatch pattern for Nornir backup tasks**: Stores platform-specific commands and prompts for Arista EOS and Cisco IOS XE in a JSON variable (`dispatch_pattern`), injects secrets without exposing them, and passes the task dict to Nornir — checking upfront that a dispatch pattern exists for the platform and failing cleanly if not (7:57–9:11).

### Closing takeaway

- "that CLI veteran, you've taken his implicit knowledge and it's no longer a single point of failure because you've added it to your code and it's in the git repo for everyone to see." (10:21–10:30).

## Where It Stops

- High-level lightning talk (10:43); shows screenshots of YAML weights, `is_step_supported`, and dispatch-pattern code briefly without publishing the repository or full 25-step list.
- Does not cover rollback/recovery workflows after a mid-upgrade failure, CI/CD testing pipelines, or how secrets are actually vaulted before injection into the Nornir task dict.

## Claims to Verify

These are stated during the talk and recorded here as claimed, not independently verified:

- Offhand reference: "Just ask L3 Harris about last week." (1:51–1:55) — no context or incident details are provided in the talk.

## Related in This Repo

- [AutoCon 6 Overview](overview.md) — Playlist index and cross-cutting themes across all 21 AutoCon 6 talks.
- [Links](../links.md) — Networking automation bookmarks.

## Transcription Notes

Auto-generated YouTube captions contain a few phonetic errors; quotes above are left as transcribed: "Norner" for Nornir (8:24, 8:47), "task deck" for task dict (8:45), "is step supported" for `is_step_supported` (7:20), and "Line Weaver Elementary" (0:17).

## References

- [Video: Maximilian Francis - The Peanut Butter & Jelly Method: Transforming Tasks into Automated Workflows](https://youtu.be/asuqh9uIgdo) (Network Automation Forum).
- [Verbatim transcript](pbj-method-maximilian-francis-transcript.txt) — 296 timestamped segments (10:43), unedited.
