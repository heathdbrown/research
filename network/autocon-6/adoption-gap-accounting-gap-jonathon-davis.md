---
type: note
summary: Jonathon Davis on measuring network automation ROI — why vendor "time saved" dashboards fail finance review, a 6-step labor-pricing method, an open-source Prometheus/Grafana starter kit, and 4 audit questions.
tags: [network-automation, autocon-6, roi, prometheus, grafana, observability, business-case]
updated: 2026-12-21
---

# The Adoption Gap Is an Accounting Gap: How to Measure What Your Automation Returned — Jonathon Davis (AutoCon 6)

Talk by Jonathon Davis (Solutions Architecture at Arkinets; 20+ years in network operations/engineering) at AutoCon 6 (Network Automation Forum) presenting a finance-defensible method to measure network automation ROI, an open-source Docker/Prometheus/Grafana starter kit, and a 4-question audit checklist. Discloses upfront that he is building a commercial product in this space, but keeps the talk focused on the MIT-licensed open-source kit (7:04–7:17, 26:17–26:19). Quotes below are verbatim from the [auto-generated transcript](adoption-gap-accounting-gap-jonathon-davis-transcript.txt) and cited by video timestamp.

## Key Points

### Why automation stalls: the accounting ceiling

- Opens with an ISP story: a Python script automated dialing 50 out-of-band modems, taking the task out of the NOC and moving checks from monthly to weekly (0:05–1:48). When leadership asked what it was worth, Davis answered "nothing because I couldn't put a number on it." (1:50–1:56).
- Argues that full adoption stalls on money, not just skills, culture, or tooling: "part of the adoption ceiling is an accounting ceiling." (4:24–6:05).
- Vendor dashboards are "a platform grading its own homework." (3:55–3:58), built from four flawed inputs (2:47–3:58):
  - **Minutes**: author's unmeasured guess, with no subtraction for ongoing human oversight (2:57–3:10).
  - **Runs**: only that platform's successful runs; excludes scripts, cron jobs, other tools, and failed runs (3:11–3:26).
  - **Cost**: treats automation as free, hiding compute and AI token burn on failed runs (3:28–3:44).
  - **Window**: cherry-picked period ("A good week times 52.", 3:48–3:53).

### The 6-step method for pricing one automation

Demonstrated using the modem script (reconstructed numbers) (7:21–15:25):

1. **Pick the unit and get a baseline from a human** (8:05–9:34): 1 monthly pass over 50 modems × ~4 min each = 200 min. *Failure mode*: guessing instead of timing the operator before they leave.
   - **Cadence trap**: script runs 52×/year (weekly), tech ran 12×/year (monthly). The extra 40 passes have no manual counterpart and "carry no labor value" — only the 12 runs a human would have done earn the baseline (8:52–9:34).
2. **Subtract oversight that stayed** (9:39–10:06): 10 min/pass to read tickets and verify the script ran → **190 net minutes**. *Failure mode*: booking oversight as zero.
3. **Charge real costs** (10:10–10:58): one-time build (~4 hrs / \$400 labor), recurring monthly (\$0 on existing box), per-run (\$0; where AI token costs belong). *Failure mode*: treating Friday-afternoon engineering time as free.
4. **Price the failures** (11:00–11:26): every run pays its per-run cost (tokens, compute, attention), but only successful runs earn value. *Failure mode*: counting only successes.
5. **Separate what finance credits** (11:29–12:56):
   - **Productivity gains**: freed hours redirected to other work (no one left payroll).
   - **Hard savings**: actual budget spend went down (e.g., stopped overtime).
   - **Cost avoidance**: planned spend that didn't happen (e.g., deferred hire).
   - "make the smaller claim because that's the one that people will believe." (12:54–12:56) — claim 38 hours/year returned (worth ~\$2,850 at \$75/hr loaded rate), *not* \$2,850 in hard savings (12:15–12:54).
6. **Take payback from trailing actuals** (13:00–13:54): pick the window *before* looking at numbers (e.g., 90 days) and divide build cost by monthly return from actual runs including slow weeks. Result for modem script: **1.7 months payback** (14:41–14:44).

- Explicitly state what the formula leaves out: weekly modem checks reduce outage **risk**, which this labor-pricing formula omits (14:56–15:25). Pointing out the weakness first makes the claim survive scrutiny.

### Open-source starter kit (Prometheus + Grafana)

- Ships as an MIT-licensed open-source Docker Compose kit with no vendor in the data path; marginal infra for teams already running Prometheus/Grafana is "one stateless Python file." (15:57–16:52, 26:17–26:19).
- Minimal 4-field event contract emitted after every run (16:56–17:21):
  - `identity` (which automation), `outcome` (success/failure), `duration`, `timestamp`.
- Works via webhooks (AWX / Ansible Automation Platform), HTTP nodes (n8n), or a 20-line bash/cron wrapper using `curl` + exit code (17:37–18:28).
- Prometheus recording rules hold the formula so it does not drift (18:32–18:58). In Q&A, explains `730` in `monthly_cost / 730` is "the average number of hours in a month." (31:25–31:39).
- Five built-in guardrails (19:01–19:43):
  1. No default for manual minutes (refuses to invent a baseline).
  2. Oversight is an explicit field in a peer-reviewable economics file.
  3. Runs with no baseline are counted as "unmodeled" and get \$0 value.
  4. Runs past the manual cadence are counted and costed, earning \$0.
  5. Productivity gains and hard savings live in separate fields and are never summed.
- Highlights a sample negative-ROI tile — an AI alarm summarizer whose token cost exceeds the 90 seconds of human time saved: "if your dashboard always shows positive numbers in the ROI section, maybe you shouldn't trust it." (20:05–20:33).
- Sample 90-day modem run history (13 passes, 3 with manual counterpart): 3 × 190 net min × \$75/hr = \$703 (matching \$2,850/yr prorated to 90 days) and 1.7-month payback (20:47–21:58).

### Four questions to audit any ROI number

1. **Whose minutes?** Measured baseline or author's guess? Was ongoing human oversight subtracted? (22:40–22:50)
2. **Which runs?** Only one platform? Only successes? (22:52–22:56)
3. **What did it cost?** Build, recurring, per-run (including AI tokens), and failed runs priced? (22:57–23:03, 24:24–24:31)
4. **In what window?** Trailing actuals or a cherry-picked "good week times 52"? (23:05–23:10)

- Audits both a typical vendor dashboard (fails all four) and his own kit (Prometheus default retention 15 days; Docker Compose sets 120 days) (23:17–24:43).
- Closing line: "report every automation run, including the failures, because if you only report the successes, then it's just marketing." (26:27–26:35).

### Q&A: quality, agility, and business impact

- When asked how to measure non-time benefits (quality, agility, risk reduction) (26:50–30:35), Davis calls them "value streams" and suggests translating known past outage costs (e.g., lost credit-card transactions) into soft savings or discounted risk-reduction estimates kept separate from hard savings (30:36–31:24).

## Where It Stops

- The starter kit's GitHub URL is shown via QR code on slides rather than spoken aloud in the transcript (16:06–16:11, 26:17–26:25).
- Skips walking through the CISSP risk-reduction ROI formula ("I'm not going to walk through it here, so grab a photo if you want to get it.", 15:28–15:38).
- Modem-script numbers are reconstructed from memory as an illustration, not stopwatched production data (7:59–8:02, 24:46–24:57).
- Non-labor benefits (quality, agility, risk reduction) are acknowledged as harder to quantify and left out of the core recording-rule formula.

## Claims to Verify

These are stated during the talk and recorded here as claimed, not independently verified:

- Open-source Automation ROI Starter Kit license (MIT) and repo URL (26:17–26:25).
- Arithmetic check: 3 passes × 190 net min = 570 min = 9.5 hrs; at \$75/hr that is **\$712.50** (spoken as "\$703" at 21:43, while 38 hrs/yr × \$75/hr = \$2,850/yr, prorated to 90/365 = **\$702.74**, which rounds to \$703).
- Build cost of "a few hours" / "four" hours vs. "\$400 in labor" (10:12–10:14, 14:33–14:36) implies \$100/hr engineering rate vs. \$75/hr NOC rate.
- Default Prometheus retention of 15 days vs. 120 days in the kit's Docker Compose file (24:34–24:43).

## Related in This Repo

- [AutoCon 6 Overview](overview.md) — Playlist index and cross-cutting themes across all AutoCon 6 talks.
- [Links](../links.md) — Networking automation bookmarks.

## Transcription Notes

Auto-generated YouTube captions contain several phonetic errors; quotes above are left as transcribed: "Al Sweigart's" (0:49, 0:52), "jar kit" for starter kit (6:27), "overside" for oversight (7:37), "item" / "bill" for build (14:33), "ADX" for AWX (17:39, 18:05), "NAN" for n8n (17:43), "unmodel runs" for unmodeled runs (19:56), "seated" for seeded (21:16), "knock hours" for NOC hours (25:15), and "stopwatching" (24:53).

## References

- [Video: Jonathon Davis - The adoption gap is an accounting gap: how to measure what your automation returned](https://youtu.be/euvPnxqzAeY) (Network Automation Forum / AutoCon 6).
- [Verbatim transcript](adoption-gap-accounting-gap-jonathon-davis-transcript.txt) — 759 timestamped segments (31:50), unedited.
