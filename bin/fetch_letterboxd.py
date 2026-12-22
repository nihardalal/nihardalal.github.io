#!/usr/bin/env python3
"""Fetch recent Letterboxd diary entries into _data/letterboxd.json for the /fun/ page.

Runs in the deploy workflow before `jekyll build` (and on the daily schedule), so the
"recently watched" widget stays current without any manual edits. Uses only the
standard library. If the feed can't be fetched, it leaves the previous data in place
(or writes an empty list) and exits 0, so the site build is never blocked.

Usage: python3 bin/fetch_letterboxd.py [username] [max_items]
"""

import html
import json
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

USERNAME = sys.argv[1] if len(sys.argv) > 1 else "niiharder"
MAX_ITEMS = int(sys.argv[2]) if len(sys.argv) > 2 else 12
OUT = Path(__file__).resolve().parent.parent / "_data" / "letterboxd.json"
NS = {"letterboxd": "https://letterboxd.com"}


def stars(rating):
    if rating is None:
        return ""
    full = int(rating)
    return "★" * full + ("½" if rating - full >= 0.5 else "")


def parse_description(raw):
    """Return (poster_url, review_text, has_spoilers) from the item's HTML description."""
    raw = raw or ""
    poster = re.search(r'<img src="([^"]+)"', raw)
    paragraphs = [html.unescape(re.sub(r"<[^>]+>", "", p)).strip() for p in re.findall(r"<p>(.*?)</p>", raw, re.S)]
    spoilers = any(p.startswith("This review may contain spoilers") for p in paragraphs)
    text = [p for p in paragraphs if p and not p.startswith("This review may contain spoilers") and not p.startswith("Watched on")]
    return (poster.group(1) if poster else None, " ".join(text), spoilers)


def main():
    url = f"https://letterboxd.com/{USERNAME}/rss/"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "personal-website-build (+https://github.com)"})
        with urllib.request.urlopen(req, timeout=30) as resp:
            root = ET.fromstring(resp.read())
    except Exception as exc:  # network error, Cloudflare page, malformed XML, ...
        print(f"WARNING: could not fetch {url}: {exc}")
        if not OUT.exists():
            OUT.write_text("[]\n", encoding="utf-8")
        return

    films = []
    for item in root.iter("item"):
        title = item.findtext("letterboxd:filmTitle", namespaces=NS)
        if not title:  # skip lists; keep diary entries only
            continue
        rating_txt = item.findtext("letterboxd:memberRating", namespaces=NS)
        rating = float(rating_txt) if rating_txt else None
        poster, review, spoilers = parse_description(item.findtext("description"))
        films.append(
            {
                "title": title,
                "year": item.findtext("letterboxd:filmYear", namespaces=NS),
                "rating": rating,
                "stars": stars(rating),
                "liked": item.findtext("letterboxd:memberLike", namespaces=NS) == "Yes",
                "rewatch": item.findtext("letterboxd:rewatch", namespaces=NS) == "Yes",
                "watched": item.findtext("letterboxd:watchedDate", namespaces=NS),
                "link": item.findtext("link"),
                "poster": poster,
                "review": review,
                "spoilers": spoilers,
            }
        )
        if len(films) >= MAX_ITEMS:
            break

    OUT.write_text(json.dumps(films, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {len(films)} films to {OUT}")


if __name__ == "__main__":
    main()
