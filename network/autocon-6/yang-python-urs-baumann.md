---
type: note
summary: Urs Baumann on why CLI and Jinja2-templated XML fail for network automation, and how pydantify converts trimmed YANG subtrees into Pydantic v2 models via pyang and datamodel-code-generator.
tags: [network-automation, autocon-6, yang, python, pydantic, pydantify, netconf, restconf, gnmi]
updated: 2026-12-21
---

# I YANG. Said No Python Developer Ever — Urs Baumann (Network Automation Forum)

Long-form session (70:20) by Urs Baumann covering why CLI screen-scraping and Jinja2-templated XML break down for automation, how software engineers work with schema-first APIs (FastAPI, OpenAPI, Pydantic), and a live walkthrough of **pydantify** — an open-source tool he initiated with university students that turns trimmed YANG subtrees into Pydantic v2 models for NETCONF, RESTCONF, and gNMI. Quotes below are verbatim from the [auto-generated transcript](yang-python-urs-baumann-transcript.txt) and cited by video timestamp.

## Key Points

### Why CLI and Jinja2 templates fall short

- Uses a recurring example ("detective Dylan", 1:16) automating RSPAN session configuration on an event and removing it afterward.
- Shows that CLI error formatting varies even on a single device — one error starts with `error`, another with `%` (4:03–4:12) — forcing screen-scraping tools like Netmiko to absorb the parsing burden ("Netmiko will catch most of this. Hopefully 99%", 4:27–4:34).
- Argues for better YANG ergonomics: "we should have more tooling to make it nice to work with YANG. It should be more convenient. It should not be a pain. We should not need to hate the whole YANG ecosystem." (4:56–5:08).
- Summarizes the split: "CLI is great for humans and sadly agents, but yeah, APIs are great for everything." (6:00–6:08).
- Criticizes templating structured XML payloads with Jinja2 ("Who has done templating for XML? ... And who of you afterwards needed to take a shower because you feel dirty?", 13:00–13:10; "this is structured data. We should not use Jinja2 in my opinion because this is very hard to test.", 13:39–13:45).
- Compares it to REST: "If you would work with a rest API, would you create the Jason with changer too? Who would? If you would, please, there's the door." (14:35–14:45).

### Schema-first APIs in the broader software ecosystem

- Contrasts REST/gRPC/GraphQL adoption with network APIs (NETCONF, RESTCONF, gNMI): "We have much more toolings to deal with gRPC because the people that using this day by day, they are software engineers. And we can be software engineers too, but we have a second job as well." (8:04–8:17).
- Highlights transaction-based config, atomic operations, candidate datastores, and clear RPC errors — noting that most RESTCONF implementations go straight to running config, though **YANG Patch** enables transactional multi-edit JSON blobs over RESTCONF (10:06–11:59).
- Demo 1 shows a FastAPI RSPAN CRUD backend backed by Pydantic models and an in-memory dict (16:17–24:56), generating Swagger/OpenAPI docs automatically, and contrasts it with generating backend stubs directly from an OpenAPI schema (22:13–25:58).
- Notes agents also benefit: "agents are very good with code because that is what they're trained on." (26:20–26:22).
- On OpenConfig vs. vendor native models: "we have open config who is a mess in my opinion because every vendor has 300 deviations from it. Or we have native models. If I have the choice, I normally go with the native model because I know these are the closest to the vendor implementation and most likely the one that works the best." (28:00–28:22).
- Explains the tooling gap: big service providers "most likely have solved the issue in C decades ago and this code is closed" (28:47–28:56), leaving network automation engineers as "a niche of a niche" (29:13).

### Existing YANG tooling and how pydantify works

- Reviews prior options: PyangBind (felt un-Pythonic and previously unmaintained), Go's **ygot** (supports YANG 1.0 for OpenConfig), and YDK (31:47–33:16). Mentions Wim Hendrickx (transcript: "Wim Hendrickson") is also building YANG tooling (36:08–36:18).
- Built **pydantify** (transcript variously writes "Pydantic" / "identify" / "pyidentify") starting in 2021–2022 with students ("I had free labors. And these free labors were called students.", 33:48–34:00) under an MIT license (36:35–36:38).
- Pipeline avoids writing a custom YANG parser:
  1. Uses **pyang** to parse YANG files, resolve deviations/augmentations, and produce an AST (39:58–40:12).
  2. Internally creates Pydantic objects on the fly to emit **JSON Schema** (40:15–40:25).
  3. Passes JSON Schema to **datamodel-code-generator** to output Python Pydantic v2 models (40:36–41:08; upgraded from v1 to v2).
- Recommends using `uv` / `uvx` to run `pyang` and `pydantify` without managing dependency conflicts (20:43–20:59, 44:06–44:16, 47:57–48:03).
- Separates runtime XML helpers into **pydantify-common** (transcript: "pyidentify common") so day-to-day code does not pull in `pyang` or `datamodel-code-generator` dependencies (53:07–53:14, 57:39–58:15).

### Live demos: trimming trees, generating models, and pushing via NETCONF

- **Demo 2 (tree discovery & generation)**: Runs `uvx pyang -f tree` on a vendor native model (~50,000 lines total, 44:36–44:53), trims depth to two levels to locate `span-items` (45:25–46:29), inspects the subtree with `--tree-path` (46:43–46:55), and runs `pydantify` with `-t` (trim path) and config-only filtering to avoid generating multi-megabyte Python files or hitting unsupported YANG features (41:36–42:24, 48:20–50:00).
- **Demo 3 (building payloads & pushing)**: Instantiates generated Pydantic classes with IDE typing via Pylance (`"I already see when I'm programming, wait, this cannot be. There is a mistake."`, 59:15–59:27). Serializes JSON with `model_dump_json()` for RESTCONF/gNMI (1:00:30–1:00:40) or XML via `pydantify-common` (1:00:09–1:00:13).
- Pushes the XML using a public alpha of async **Nornir** + **Scrapli** (transcript: "Nonius async and Scapy") over NETCONF: lock candidate store, discard, configure, validate, commit-confirmed, commit, and unlock (1:01:37–1:02:55). Also shows a `replace` operation for atomic replacement of monitor items (1:03:38–1:03:56).

### Known limitations and YANG-to-JSON-Schema gaps

- **Context-aware / XPath validation**: "YANG is an extremely powerful schema language. It's way more powerful compared to JSON schema." (34:31–34:40). Cross-tree constraints require rendering the tree at least twice and are not supported (35:09–35:38, 1:04:26–1:04:36).
- **YANG list keys**: Because JSON Schema has no concept of keyed lists, generated Pydantic models do not auto-enforce YANG list keys (50:47–53:36).
- **Leafrefs**: Not validated or modeled as pointers; data is duplicated rather than referenced (54:05–54:41, 1:05:58–1:06:06).
- **Data types**: `bits` and `decimal64` do not map 1:1 (e.g., `decimal64` maps to string, 1:04:38–1:04:56).
- **XML regex dialect**: YANG uses XML Schema regexes not directly supported in Python; `pydantify` does simple replacements that cover most but not all cases (1:05:02–1:05:38).
- **YANG `empty` type**: Encoded in JSON per RFC as a 1-element list of `null`; modeled as a list of `None` with `min=1, max=1` ("Kind of I don't feel it is very sexy", 1:06:34–1:07:17).
- **Naming & maintenance**: Generated class names are verbose ("very unsexy", 1029–1030 / 51:21–51:27). Baumann notes he only knows of a couple of users and asks for feedback/contributions (51:33–52:06, 1:08:13–1:08:19).

## Where It Stops

- Focuses on configuration payloads rather than state/observability streaming (48:52–49:01).
- Explicitly acknowledges ~60 additional reference slides in the PDF deck that were not walked through on stage (1:09:55–1:10:02).
- Does not solve full YANG validation (XPath, `leafref`, `must`/`when`, list keys); still recommends validating generated XML against the YANG schema or on-device candidate datastore (35:44–35:54, 1:06:06–1:06:17).

## Claims to Verify

These are stated during the talk and recorded here as claimed, not independently verified:

- OpenConfig models having "300 deviations" per vendor (28:04–28:10).
- `ygot` only supporting YANG 1.0 (32:57–33:05).
- PyangBind maintenance status and YDK being unmaintained "for the last 10 years" (31:47–32:02, 33:09–33:16).
- `datamodel-code-generator` having "a couple of 10,000 of stars" (55:29–55:35).
- `pydantify` license being MIT ("if I'm not completely mistaken", 36:35–36:38).

## Related in This Repo

- [AutoCon 6 Overview](overview.md) — Playlist index and cross-cutting themes across all 21 AutoCon 6 talks.
- [Links](../links.md) — Networking automation bookmarks.

## Transcription Notes

Auto-generated YouTube captions contain frequent phonetic errors, especially for tool names; quotes above are left as transcribed: "our spans" / "Airspen" / "ER span" for RSPAN/ERSPAN (1:29, 18:50, 56:18), "greenscaping" for screen-scraping (4:17), "pause" / "pausing" for parse/parsing (5:37, 44:46), "rest comp" / "net rest comp" for RESTCONF (11:03, 1:00:36), "GMI" for gNMI (27:30, 1:00:40), "Jason" for JSON (14:41, 34:40), "changer too" / "ginger" for Jinja2 (14:41, 38:03, 55:15), "Pyangetic" / "identify" / "pyidentify" / "pygentic" / "Pydantic" (when referring to the YANG-to-Pydantic tool) for **pydantify** (33:43, 47:59, 53:09, 54:10, 57:42), "Pi Yang" for `pyang` (39:58), "Wim Hendrickson" for Wim Hendrickx (36:08), "wipe code" for vibe code (36:29), "Nonius async and Scapy" for Nornir async and Scrapli (1:01:40–1:01:45), "Nuns" for `None` (1:07:04), and "pytonic" for Pythonic (1:07:24).

## References

- [Video: Urs Baumann - I YANG. Said No Python Developer Ever](https://youtu.be/EJnhBOjT2ag) (Network Automation Forum).
- [Verbatim transcript](yang-python-urs-baumann-transcript.txt) — 1424 timestamped segments (70:20), unedited.
