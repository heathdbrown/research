from __future__ import annotations

import argparse
import datetime as dt
import email.utils
import html
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

RSS_URL = "https://api.substack.com/feed/podcast/458709.rss"
SHOW_SLUG = "pragmatic-engineer"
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


def clean_p(p: str) -> str:
    t = re.sub(r"<br\s*/?>", " ", p)
    t = re.sub(r"<[^>]+>", "", t)
    t = html.unescape(t)
    t = re.sub(r"\s+", " ", t).strip()
    return t


def extract_paragraphs(description_html: str) -> list[str]:
    ps = re.findall(r"<p[^>]*>(.*?)</p>", description_html, flags=re.S | re.I)
    out: list[str] = []
    for p in ps:
        t = clean_p(p)
        if t:
            out.append(t)
    return out


def is_boiler(p: str) -> bool:
    pl = p.lower()
    if pl.startswith("brought to you by"):
        return True
    if pl.startswith("production and marketing"):
        return True
    if pl.startswith("get full access"):
        return True
    if pl.startswith("timestamps"):
        return True
    if pl.startswith("the pragmatic engineer deepdives"):
        return True
    if pl.startswith("references and"):
        return True
    if pl.startswith("listen now on"):
        return True
    if pl.startswith("where to find"):
        return True
    if pl.startswith("in this episode, we cover"):
        return True
    if p.strip() in ("—", "-", "--"):
        return True
    if re.match(r"^•\s", p):
        return True
    if re.match(r"^\d{1,2}:\d{2}\s", p):
        return True
    return False


def extract_timestamps(description_html: str) -> list[str]:
    ps = re.findall(r"<p[^>]*>(.*?)</p>", description_html, flags=re.S | re.I)
    paras = [clean_p(p) for p in ps]
    paras = [p for p in paras if p]
    in_ts = False
    out: list[str] = []
    for p in paras:
        pl = p.lower()
        if pl == "timestamps":
            in_ts = True
            continue
        if in_ts:
            if pl in ("—", "-", "--") or pl.startswith("the pragmatic engineer deepdives") or pl.startswith("references and") or pl.startswith("production and marketing"):
                break
            m = re.match(r"^(\d{1,2}:\d{2}(?::\d{2})?)\s+(.+)$", p)
            if m:
                out.append(m.group(2).strip())
    # de-dupe while preserving order
    seen = set()
    deduped = []
    for t in out:
        k = t.lower()
        if k in seen:
            continue
        seen.add(k)
        deduped.append(t)
    return deduped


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
    deduped: list[str] = []
    for line in lines:
        if not deduped or deduped[-1] != line:
            deduped.append(line)
    text = " ".join(deduped)
    text = re.sub(r"\s+", " ", text).strip()
    if len(text) > max_chars:
        text = text[:max_chars].rsplit(" ", 1)[0].rstrip() + "..."
    return text


def build_markdown(item: ET.Element) -> tuple[str, str]:
    title = text_of(item, "title") or "Untitled episode"
    link = text_of(item, "link")
    pub = parse_pub_date(text_of(item, "pubDate"))
    description = text_of(item, "description")
    paragraphs = extract_paragraphs(description)
    clean = [p for p in paragraphs if not is_boiler(p)]
    summary = " ".join(clean[:2]).strip()
    if not summary:
        summary = clean_p(text_of(item, "itunes:subtitle") or description)
    summary = re.sub(r"\s+", " ", summary).strip()
    topics = extract_timestamps(description)

    transcript = ""
    transcript_el = item.find("podcast:transcript", NS)
    if transcript_el is not None:
        transcript = (transcript_el.attrib.get("url") or "").strip()
    audio = ""
    enc = item.find("enclosure")
    if enc is not None:
        audio = (enc.attrib.get("url") or "").strip()

    # stable slug from episode page URL when possible
    slug_source = link.rstrip("/").split("/")[-1] if link else title
    slug = slugify(slug_source)
    filename = f"{SHOW_SLUG}-{slug}.md"

    summary_line = summary or f"Pragmatic Engineer podcast episode: {title}."
    summary_line = summary_line.replace('"', "'")
    if len(summary_line) > 180:
        summary_line = summary_line[:177].rstrip() + "..."

    transcript_excerpt = fetch_transcript_excerpt(transcript) if transcript else ""

    lines: list[str] = [
        "---",
        "type: note",
        f"summary: {summary_line}",
        "tags: [podcast, pragmatic-engineer, software-engineering]",
        f"updated: {pub}",
        "---",
        "",
        f"# {title}",
        "",
        f"- Show: [The Pragmatic Engineer]({link})" if link else "- Show: The Pragmatic Engineer",
        f"- Published: {pub}",
    ]
    if audio:
        lines.append(f"- Audio: {audio}")
    if transcript:
        lines.append(f"- Transcript (VTT): {transcript}")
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
        lines.append("- (See episode page for topic details.)")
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
        "- [Pragmatic Engineer Podcast](https://newsletter.pragmaticengineer.com/podcast)",
        "- [Pragmatic Engineer Podcast RSS feed](https://api.substack.com/feed/podcast/458709.rss)",
        "",
    ]
    return filename, "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Sync Pragmatic Engineer podcast episode notes into this folder.")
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
        if not args.include_transcript:
            t = item.find("podcast:transcript", NS)
            if t is not None:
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
