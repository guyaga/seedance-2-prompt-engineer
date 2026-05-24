#!/usr/bin/env python3
"""
Search a community-curated Seedance 2.0 prompt library (e.g. the youmind.com
export) for inspirational matches before writing a fresh prompt.

The library CSV is NOT bundled with this repo (those prompts are authored by
the community and should be fetched from the original source). The script
looks for it in this order:

  1. --csv <path>  argument
  2. $YOUMIND_LIBRARY_CSV environment variable
  3. ~/Downloads/seedance-2-0-prompts-*.csv  (most recent)

Get the CSV from:  https://youmind.com/seedance-2-0-prompts  (export)

Usage
-----
  # Top 3 English matches for "cyberpunk chase"
  python library_search.py "cyberpunk chase" --lang en --limit 3

  # Mixed languages, top 5
  python library_search.py "kung fu master rooftop"

  # JSON output (for the skill to consume programmatically)
  python library_search.py "noir detective" --json --limit 2

  # Random sample (no query) for inspiration
  python library_search.py --random --limit 5

  # Filter by minimum content length (for substantial prompts only)
  python library_search.py "wedding scene" --min-length 500
"""

from __future__ import annotations

import argparse
import csv
import glob
import json
import os
import random
import re
import sys
from pathlib import Path

csv.field_size_limit(50_000_000)

DEFAULT_GLOBS = [
    str(Path.home() / "Downloads" / "seedance-2-0-prompts-*.csv"),
]


def detect_lang(s: str) -> str:
    """Cheap language sniffer: JP > ZH > EN > other."""
    if not s:
        return "other"
    head = s[:300]
    if any(("぀" <= c <= "ゟ") or ("゠" <= c <= "ヿ") for c in head):
        return "JP"
    if any("一" <= c <= "鿿" for c in head):
        return "ZH"
    if any(c.isascii() and c.isalpha() for c in head):
        return "EN"
    return "other"


def resolve_csv_path(arg_path: str | None) -> Path:
    if arg_path:
        p = Path(arg_path).expanduser()
        if not p.is_file():
            die(f"CSV not found: {p}")
        return p
    env = os.environ.get("YOUMIND_LIBRARY_CSV")
    if env:
        p = Path(env).expanduser()
        if p.is_file():
            return p
    candidates: list[Path] = []
    for pattern in DEFAULT_GLOBS:
        candidates.extend(Path(p) for p in glob.glob(pattern))
    if not candidates:
        die(
            "could not find a Seedance prompt library CSV. "
            "Download one from https://youmind.com/seedance-2-0-prompts and either:\n"
            "  - pass --csv <path>\n"
            "  - set $YOUMIND_LIBRARY_CSV\n"
            "  - put it in ~/Downloads/ as seedance-2-0-prompts-*.csv"
        )
    candidates.sort(key=lambda p: p.stat().st_mtime, reverse=True)
    return candidates[0]


def die(msg: str, code: int = 1) -> None:
    print(f"error: {msg}", file=sys.stderr)
    sys.exit(code)


def tokenize(s: str) -> list[str]:
    return [t for t in re.findall(r"[A-Za-zÀ-ɏ一-鿿぀-ゟ゠-ヿ]+", s.lower()) if len(t) > 1]


def score(row: dict, query_tokens: list[str]) -> float:
    if not query_tokens:
        return 0.0
    title = (row.get("title") or "").lower()
    desc = (row.get("description") or "").lower()
    content = (row.get("content") or "").lower()

    s = 0.0
    for tok in query_tokens:
        # Title hits are most valuable.
        s += 5.0 * title.count(tok)
        # Description hits are moderately valuable.
        s += 2.0 * desc.count(tok)
        # Content hits get diminishing returns (cap at 5 per token).
        s += min(content.count(tok), 5) * 1.0
    return s


def parse_author(s: str) -> tuple[str, str]:
    if not s:
        return "", ""
    try:
        obj = json.loads(s)
        return obj.get("name", "") or "", obj.get("link", "") or ""
    except Exception:
        return s, ""


def parse_url_list(s: str) -> list[str]:
    """Parse the sourceReferenceImages / sourceVideos columns.

    Items are sometimes plain URL strings, sometimes objects like
    {id, url, thumbnail, caption}. Normalize to a flat list of URLs.
    """
    if not s:
        return []
    try:
        items = json.loads(s)
    except Exception:
        return []
    out: list[str] = []
    for item in items:
        if isinstance(item, str):
            out.append(item)
        elif isinstance(item, dict):
            url = item.get("url") or item.get("thumbnail") or ""
            if url:
                out.append(url)
    return out


def shape_row(row: dict, content_max: int) -> dict:
    name, link = parse_author(row.get("author", ""))
    content = row.get("content") or ""
    if content_max and len(content) > content_max:
        content = content[: content_max - 1] + "…"
    return {
        "id": row.get("id"),
        "title": row.get("title"),
        "description": row.get("description"),
        "content": content,
        "language": detect_lang(row.get("content", "")),
        "source": row.get("sourceLink"),
        "author_name": name,
        "author_link": link,
        "reference_images": parse_url_list(row.get("sourceReferenceImages", "")),
        "source_videos": parse_url_list(row.get("sourceVideos", "")),
        "published": row.get("sourcePublishedAt"),
    }


def render_markdown(shaped: list[dict]) -> str:
    out: list[str] = []
    for i, r in enumerate(shaped, 1):
        out.append(f"## {i}. {r['title']}  ·  [{r['language']}]")
        if r["description"]:
            out.append(f"*{r['description']}*\n")
        author = r["author_name"]
        if author:
            link = r["author_link"]
            byline = f"[{author}]({link})" if link else author
            out.append(f"**by:** {byline}")
        if r["source"]:
            out.append(f"**source:** {r['source']}")
        if r["reference_images"]:
            out.append(f"**reference images ({len(r['reference_images'])}):**")
            for u in r["reference_images"][:5]:
                out.append(f"  - {u}")
        if r["source_videos"]:
            out.append(f"**source videos ({len(r['source_videos'])}):**")
            for u in r["source_videos"][:3]:
                out.append(f"  - {u}")
        out.append("\n```")
        out.append(r["content"])
        out.append("```\n")
    return "\n".join(out)


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(
        description="Search a Seedance 2.0 community prompt library CSV.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    p.add_argument("query", nargs="?", default="", help="Search terms. Omit with --random for random sampling.")
    p.add_argument("--csv", help="Path to the prompt library CSV.")
    p.add_argument("--lang", choices=["en", "zh", "jp", "any"], default="any",
                   help="Filter by language (default: any).")
    p.add_argument("--limit", type=int, default=3, help="Number of results (default: 3).")
    p.add_argument("--min-length", type=int, default=0, help="Skip prompts shorter than this many chars.")
    p.add_argument("--max-length", type=int, default=0, help="Skip prompts longer than this many chars (0 = no limit).")
    p.add_argument("--random", action="store_true", help="Random sample, ignores query ranking.")
    p.add_argument("--json", action="store_true", help="Emit JSON instead of markdown.")
    p.add_argument("--content-max", type=int, default=2500,
                   help="Truncate prompt content to this many chars in output (default: 2500).")
    return p.parse_args()


def main() -> None:
    args = parse_args()
    csv_path = resolve_csv_path(args.csv)
    if not args.json:
        print(f"[library: {csv_path}]\n", file=sys.stderr)

    query_tokens = tokenize(args.query) if args.query else []
    lang_filter = args.lang.upper() if args.lang != "any" else None

    rows: list[dict] = []
    with csv_path.open(encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            content = r.get("content") or ""
            if args.min_length and len(content) < args.min_length:
                continue
            if args.max_length and len(content) > args.max_length:
                continue
            if lang_filter and detect_lang(content) != lang_filter:
                continue
            rows.append(r)

    if args.random or not query_tokens:
        random.shuffle(rows)
        chosen = rows[: args.limit]
    else:
        scored = [(score(r, query_tokens), r) for r in rows]
        scored = [s for s in scored if s[0] > 0]
        scored.sort(key=lambda x: x[0], reverse=True)
        chosen = [r for _, r in scored[: args.limit]]

    if not chosen:
        die("no matches. Try a broader query, switch --lang any, or use --random.")

    shaped = [shape_row(r, args.content_max) for r in chosen]
    if args.json:
        print(json.dumps(shaped, indent=2, ensure_ascii=False))
    else:
        print(render_markdown(shaped))


if __name__ == "__main__":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    main()
