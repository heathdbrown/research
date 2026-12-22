---
type: note
summary: Eric Chou on AI evaluation for network automation — replacing "hope driven development" with ground-truth reference datasets, offline/online eval loops, LLM-as-a-judge rubrics, and industry case studies (Abridge, DoorDash, Alibaba Cloud, Tokyo SIONet).
tags: [network-automation, autocon-6, ai-evaluation, llm-judge, ground-truth, guardrails, reliability]
updated: 2026-12-21
---

# Stop Funding Hallucinations: A Technologist's Guide to Business Success w/ AI Evaluation — Eric Chou (AutoCon 6)

Talk by Eric Chou at AutoCon 6 (Network Automation Forum) arguing that moving AI from pilot demos to production requires treating evaluation as a product discipline rather than waiting for larger context windows or better frontier models. Quotes below are verbatim from the [auto-generated transcript](ai-evaluation-eric-chou-transcript.txt) and cited by video timestamp.

## Key Points

### The gap: probabilistic models vs. deterministic operations

- Opens with a room poll: nearly 100% use AI in some capacity, while only "five" hands are raised for fully autonomous agents in production (0:38–1:04).
- Frames the core disconnect: "models are probabilities" while "most of our operations are need to be deterministic" (4:10–4:33). "99 sounds 99% sounds pretty good until your life depends on it." (5:06–5:08), illustrated with a joke about a military parachute CEO refusing to jump with a 99%-reliable parachute (4:37–5:03).
- Deciding how much agency to grant AI must happen "workflow by workflow, not a gut feel" and "should grow slowly, deliberately, and we have to have a way to constantly evaluate it." (6:15–6:53).

### "Hope driven development" and why pilots fail in production

- Coins "hope driven development" (7:08–7:10) for shipping beta AI apps straight into production. Identifies two root causes leading to a third outcome (6:56–8:28):
  - **Curated demos**: pilots use curated data and questions, then hit unpredicted edge cases and user behavior in production (7:24–7:43).
  - **Silent drift**: model swaps, new skills, or new MCP servers are added intuitively without documentation or measurement, so teams "can't actually pinpoint the the causation of those changes." (7:45–8:22).
  - **Result**: loss of trust, leadership confidence, and budget (8:19–8:28).
- Rejects waiting for better prompts or bigger models: "the fix is uh is not a better prompt, right? We can't just go and ask AI that, you know, please don't hallucinate." (8:37–8:46).
- Larger context windows alone do not solve retrieval quality; compares stuffing everything into a 2M-token window to *Where's Waldo*: "It's easier to pick Waldo out from 20 people and it's harder to pick Waldo out from 2,000 people." (31:20–31:40).

### Ground truth before public benchmarks

- Core takeaway: "if you can't write down what right looks like, you just can't measure it." (9:56–10:01). Define pass/fail criteria (or a 1–5 rubric) and build a reference dataset before production rollout (9:12–10:18).
- Public LLM leaderboards are useful only as a starting point because "those model benchmarks are using um they're using public reference data set. You they're not using your data set. They're not using your ground truth" (10:57–11:07).
- "the model needs to prove itself that they they're better for your application and your process." (11:47–11:50).

### Two-phase evaluation framework (offline + continuous online loop)

References a Maven course ("problem first AI approach", 12:12–12:22) simplified into two continuous phases:

- **Phase 1 — Offline evaluation (pre-production)** (12:36–14:50):
  1. Understand evaluation context: target workflow, users, and business role (12:41–12:52).
  2. Build a reference dataset from real examples (wikis, knowledge bases, ticketing systems), using synthetic examples only as a temporary bootstrap (12:53–13:25).
  3. Define agreed-upon evaluation metrics/rubrics (13:25–13:54).
  4. Test with "10, 20, 30 examples" offline, iterating on prompts/models until accepted, then commit prompts, context, and model selections as code so production changes require documentation and accountability (13:58–14:37).
- **Phase 2 — Online continuous evaluation (production)** (14:53–18:22):
  1. Log and filter traces to a centralized location because humans "just don't scale" in production (15:28–16:02).
  2. Deploy an **LLM judge** given the explicit offline rubric (A, B, C, D criteria) rather than asking generally whether a response is good or bad (16:02–16:37).
  3. Optionally add real-time guardrails (16:44–17:15).
  4. Bucketize production failures/edge cases and feed them back into Phase 1 as the new labeled ground-truth dataset, replacing any initial synthetic data (17:19–18:22).

### Build vs. buy — own your ground truth

- For both agents (e.g., LangGraph, LangChain, vendor assistants) and evaluation platforms (e.g., open-source Arize Phoenix, vendor Arize AX, LangSmith), the answer is "it depends" (18:27–19:28).
- Non-negotiable rule: "the thing that you don't want to outsource is your ground truth, right? You should always own your truth. You should always own your data. You should always own your application" (19:28–19:40).

### Industry and networking case studies

- **Healthcare clinical note-taking (Abridge, transcribed "a bridge")**: built 10,000+ realistic doctor-patient encounters labeled by 1,000+ hours of board-certified physicians, grading each claim for support and error severity (20:45–21:36). Highlights subtle real-time speech errors (e.g., patient briefly saying "yes" to Prozac before correcting themselves, causing a false claim, 22:01–22:39). Used controlled single-variable comparisons across models (GPT-4 vs. GPT-4o) to tie model changes to numerical data (23:04–23:40).
- **DoorDash Dasher support**: classifies errors by severity — low-severity policy questions allow wider margin, while high-severity financial questions (refunds) trigger real-time guardrails and an LLM judge that "will punt it to a a real agent" (23:41–25:20). LLM judge checks response accuracy, retrieval correctness, grammar/language, and empathetic tone (27:56–28:27). Cites "90% fewer hallucination, 99% fewer severe compliance issues." (25:36–25:41).
- **Alibaba Cloud ("Bian", transcribed "BN" / "Baan")**: network troubleshooting tool evaluated systematically with ground truth and metrics, published after 10 months of production use (25:56–27:30).
- **Tokyo SIONet (transcribed "Shownet", University of Tokyo)**: multi-vendor demo network (~700 devices) using what Chou calls "naive evaluation" — a single operator pressing a good/bad button on chat responses with no formal ground truth, making results harder to generalize or act on compared to Alibaba Cloud (28:29–30:05).
- **Ongoing research**: highlights Ratul Mahajan (University of Washington) and the "self-defining systems" study using agentic AI and surgical "collective memory" retrieval rather than dumping everything into the context window (30:06–32:20).

### Q&A: reasoning models vs. SLMs

- When asked about small language models (SLMs) fine-tuned on local data (33:02–33:30), Chou notes newer reasoning models (since DeepSeek) let smaller-parameter models match larger ones by breaking tasks into steps, advising teams to evaluate results from reasoning models rather than older non-reasoning LLMs (34:08–35:01).

### Actionable Monday takeaway

- "pick a workflow, write down the the true uh ground truth examples and turn them into an evaluation set" — "If we don't fund the hallucination, we want to fund the evaluation and we want to do that before we give up agency." (32:22–32:58).

## Where It Stops

- Case-study deck links are deferred to the published slides ("the links will be in the deck once it's being available", 3:48–3:50), so exact paper titles and URLs are not named in the transcript.
- Does not demonstrate a live evaluation pipeline, rubric YAML/JSON schema, or Arize Phoenix / LangSmith setup.
- Mentions Alibaba Cloud's troubleshooting improvement inconsistently while speaking ("reduce the uh you know, troubleshooting by 20% faster, I think" then "90% um yeah, I'm sorry, 20% more on the uh on the data", 27:22–27:34).

## Claims to Verify

These are stated during the talk and recorded here as claimed, not independently verified:

- Abridge case study: "10,000 plus a realistic encounters", "thousand uh plus hours of board certified physicians", and supported-claim scores "97 uh 70%" vs. "82% for, you know, Chat GPT 40" (21:13–21:24, 23:06–23:12).
- DoorDash Dasher support results: "90% fewer hallucination, 99% fewer severe compliance issues" (25:36–25:41).
- Alibaba Cloud Bian paper published at SIGCOMM 2025 ("20 25 in the sitcom") after 10 months of use, improving troubleshooting by ~20% (27:11–27:34).
- Tokyo SIONet scale of "700 devices or so" (28:46).
- Ratul Mahajan / UW "self-defining systems" research study and mailing list (30:12–30:25, 32:14–32:20).

## Related in This Repo

- [AutoCon 6 Overview](overview.md) — Playlist index and cross-cutting themes across all AutoCon 6 talks.
- [Agentic Networking — John Capobianco](agentic-networking-john-capobianco.md) — Contrasting perspective emphasizing autonomous loops and back-pressure tests over formal LLM-judge eval frameworks.
- [Links](../links.md) — Networking automation bookmarks.

## Transcription Notes

Auto-generated YouTube captions contain several phonetic errors; quotes above are left as transcribed: "contact window" for context window (2:51, 2:55), "a genic" for agentic (12:19), "contacts" for context (14:20, 14:37), "arise Phoenix" / "arise AX" for Arize Phoenix / Arize AX (19:19, 19:21), "a bridge" for Abridge (20:45), "Chat GPT 40" / "40" for GPT-4o (23:12, 23:27, 23:39), "tour go BN" / "BN" / "Baan" for Alibaba Cloud's *Bian* (26:00, 26:10, 27:31, 29:09), "20 25 in the sitcom" for SIGCOMM 2025 (27:13), "Shownet" for SIONet (28:34, 28:41, 29:17), "punitor" for punt to a (27:45), "ragging" for RAG (31:52), and "smaller perimeter models" for smaller parameter models (34:21–34:22).

## References

- [Video: Eric Chou - Stop Funding Hallucinations: A Technologist's Guide to Business Success w/ AI Evaluation](https://youtu.be/MFKgJKlcmzo) (Network Automation Forum / AutoCon 6).
- [Verbatim transcript](ai-evaluation-eric-chou-transcript.txt) — 962 timestamped segments (35:15), unedited.
