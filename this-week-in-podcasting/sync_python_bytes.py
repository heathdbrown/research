from __future__ import annotations

import argparse
import datetime as dt
import email.utils
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

RSS_URL = "https://pythonbytes.fm/episodes/rss"
SHOW_SLUG = "python-bytes"
NS = {
    "itunes": "http://www.itunes.com/dtds/podcast-1.0.dtd",
    "content": "http://purl.org/rss/1.0/modules/content/",
    "podcast": "https://podcastindex.org/namespace/1.0",
    "atom": "http://www.w3.org/2005/Atom",
}


def slugify(text: str) -> str:
    text = text.lower().strip()
    text = re.sub(r"[^a-z0-9]+", "-", text)
    text = re.sub(r"-+", "-", text).strip("-")
    return text or "episode"


def text_of(elem: ET.Element | None, path: str, default: str = "") -> str:
    if elem is None:
        return default
    found = elem.find(path, NS)
    if found is None or found.text is None:
        return default
    return found.text.strip()


def parse_pub_date(value: str) -> str:
    if not value:
        return dt.date.today().isoformat()
    try:
        parsed = email.utils.parsedate_to_datetime(value)
        return parsed.date().isoformat()
    except Exception:
        return dt.date.today().isoformat()


def fetch_bytes(url: str, timeout: int = 30) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": "research-sync/1.0"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read()


def episode_number(item: ET.Element, title: str, link: str) -> str:
    num = text_of(item, "itunes:episode")
    if num:
        return num
    m = re.search(r"#(\d+)", title)
    if m:
        return m.group(1)
    m = re.search(r"/show/(\d+)/", link)
    if m:
        return m.group(1)
    return "0"


def clean_summary(summary: str) -> str:
    summary = re.sub(r"\s+", " ", summary).strip()
    return summary


def fetch_transcript_excerpt(vtt_url: str, max_chars: int = 1200, timeout: int = 30) -> str:
    """Fetch a VTT transcript and return a small plain-text excerpt for summarization."""
    if not vtt_url:
        return ""
    try:
        raw = fetch_bytes(vtt_url, timeout=timeout).decode("utf-8", errors="replace")
    except Exception:
        return ""
    lines: list[str] = []
    for line in raw.splitlines():
        line = line.strip().lstrip("\ufeff")
        if not line or line == "WEBVTT" or line.startswith("NOTE"):
            continue
        if "-->" in line:
            continue
        if re.match(r"^\d+$", line):
            continue
        line = re.sub(r"<[^>]+>", "", line)
        line = re.sub(r"\s+", " ", line).strip()
        if line:
            lines.append(line)
    # collapse consecutive duplicates (common in VTT captions)
    deduped: list[str] = []
    for line in lines:
        if not deduped or deduped[-1] != line:
            deduped.append(line)
    text = " ".join(deduped)
    text = re.sub(r"\s+", " ", text).strip()
    if len(text) > max_chars:
        text = text[:max_chars].rsplit(" ", 1)[0].rstrip() + "..."
    return text


def extract_topics(description_html: str) -> list[str]:
    # RSS descriptions contain an HTML topics list; keep extraction simple/robust.
    topics: list[str] = []
    for m in re.finditer(r"<li><strong><a [^>]*>(.*?)</a></strong></li>", description_html, flags=re.I | re.S):
        topic = re.sub(r"<[^>]+>", "", m.group(1))
        topic = re.sub(r"\s+", " ", topic).strip()
        if topic and topic.lower() not in {"extras", "joke"}:
            topics.append(topic)
    if not topics:
        for m in re.finditer(r"<li><strong>(.*?)</strong></li>", description_html, flags=re.I | re.S):
            topic = re.sub(r"<[^>]+>", "", m.group(1))
            topic = re.sub(r"\s+", " ", topic).strip()
            if topic and topic.lower() not in {"extras", "joke"} and not topic.startswith("http"):
                topics.append(topic)
    # de-dupe while preserving order
    seen = set()
    out = []
    for t in topics:
        k = t.lower()
        if k in seen:
            continue
        seen.add(k)
        out.append(t)
    return out


def build_markdown(item: ET.Element) -> tuple[str, str]:
    title = text_of(item, "title") or "Untitled episode"
    link = text_of(item, "link")
    pub = parse_pub_date(text_of(item, "pubDate"))
    num = episode_number(item, title, link)
    summary = clean_summary(text_of(item, "itunes:summary") or text_of(item, "description"))
    description = text_of(item, "description")
    topics = extract_topics(description)
    transcript = ""
    transcript_el = item.find("podcast:transcript", NS)
    if transcript_el is not None:
        transcript = (transcript_el.attrib.get("url") or "").strip()
    audio = ""
    enc = item.find("enclosure")
    if enc is not None:
        audio = (enc.attrib.get("url") or "").strip()

    slug = slugify(title.replace(f"#{num}", ""))
    filename = f"{SHOW_SLUG}-{int(num):03d}-{slug}.md" if num.isdigit() else f"{SHOW_SLUG}-{slug}.md"

    summary_line = summary or f"Python Bytes episode {num} show notes and transcript summary."
    # Keep frontmatter summary to one line.
    summary_line = summary_line.replace('"', "'")
    if len(summary_line) > 180:
        summary_line = summary_line[:177].rstrip() + "..."

    display_title = title.strip()
    transcript_excerpt = fetch_transcript_excerpt(transcript) if transcript else ""

    lines: list[str] = [
        "---",
        "type: note",
        f"summary: {summary_line}",
        "tags: [podcast, python, python-bytes]",
        f"updated: {pub}",
        "---",
        "",
        f"# {display_title}",
        "",
        f"- Show: [Python Bytes]({link})" if link else "- Show: Python Bytes",
        f"- Published: {pub}",
        f"- Episode: {num}",
    ]
    if audio:
        lines.append(f"- Audio: {audio}")
    if transcript:
        lines.append(f"- Transcript (VTT): {transcript}")
    if link:
        lines.append(f"- Show notes (Markdown): {link}.md")
    lines += [
        "",
        "## Summary",
        "",
        summary or "(No summary available in feed.)",
        "",
        "## Topics",
        "",
    ]
    if topics:
        for t in topics:
            lines.append(f"- {t}")
    else:
        lines.append("- (See show notes link for topic details.)")
    lines += [
        "",
        "## Notes",
        "",
    ]
    if transcript_excerpt:
        lines += [
            "Transcript excerpt (auto-captured; verify against full transcript):",
            "",
            f"> {transcript_excerpt}",
            "",
        ]
    else:
        lines += ["- Add personal takeaways or transcript-derived highlights here.", ""]
    lines += [
        "## References",
        "",
        f"- [Episode page]({link})" if link else "- Episode page unavailable",
        "- [Python Bytes AI integration](https://pythonbytes.fm/ai-integration)",
        "- [Python Bytes RSS feed](https://pythonbytes.fm/episodes/rss)",
        "",
    ]
    return filename, "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Sync Python Bytes episode notes into this folder.")
    parser.add_argument("--limit", type=int, default=5, help="Number of most recent episodes to sync (default: 5).")
    parser.add_argument("--force", action="store_true", help="Overwrite existing episode files.")
    parser.add_argument("--include-transcript", action="store_true", help="Fetch and include a short transcript excerpt (slower).")
    parser.add_argument("--dry-run", action="store_true", help="Show what would be written without writing files.")
    args = parser.parse_args()

    root = Path(__file__).resolve().parent
    rss = fetch_bytes(RSS_URL)
    channel = ET.fromstring(rss).find("channel")
    if channel is None:
        print("ERROR: RSS feed missing channel element", file=sys.stderr)
        return 1

    items = channel.findall("item")[: max(args.limit, 0)]
    wrote = 0
    skipped = 0
    for item in items:
        # Optionally suppress transcript fetch by monkeypatching via local flag
        if not args.include_transcript:
            t = item.find("podcast:transcript", NS)
            if t is not None:
                # temporarily hide transcript URL so build_markdown skips fetch
                t.attrib["_url"] = t.attrib.get("url", "")
                t.attrib["url"] = ""
        filename, content = build_markdown(item)
        if not args.include_transcript:
            t = item.find("podcast:transcript", NS)
            if t is not None and "_url" in t.attrib:
                t.attrib["url"] = t.attrib.pop("_url")
        path = root / filename
        if path.exists() and not args.force:
            skipped += 1
            print(f"SKIP {filename} (exists)")
            continue
        if args.dry_run:
            print(f"WOULD WRITE {filename}")
            wrote += 1
            continue
        path.write_text(content, encoding="utf-8", newline="\n")
        print(f"WROTE {filename}")
        wrote += 1

    print(f"Done. wrote={wrote} skipped={skipped} total_considered={len(items)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
