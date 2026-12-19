"""Fetch the game list from soaringgames.itch.io and write assets/itch-games.json.

itch.io sends no CORS headers, so the homepage can't read the profile directly;
this runs on a schedule (see .github/workflows/itch-games.yml) and commits the result.
"""
import html
import json
import re
import sys
import urllib.request
from pathlib import Path

PROFILE = "https://soaringgames.itch.io/"
OUT = Path(__file__).resolve().parent.parent / "assets" / "itch-games.json"


def field(pattern, text):
    m = re.search(pattern, text, re.S)
    return html.unescape(m.group(1).strip()) if m else None


def main():
    req = urllib.request.Request(PROFILE, headers={"User-Agent": "Mozilla/5.0"})
    page = urllib.request.urlopen(req, timeout=30).read().decode("utf-8")

    games = []
    for cell in page.split('class="game_cell ')[1:]:
        url = field(r'href="([^"]+)"', cell)
        title = field(r'class="title game_link"[^>]*>([^<]*)<', cell)
        if not url or not title:
            continue
        games.append({
            "title": title,
            "url": url,
            "cover": field(r'data-lazy_src="([^"]+)"', cell),
            "tagline": field(r'class="game_text"[^>]*>([^<]*)<', cell),
        })

    if not games:
        sys.exit("no games found; itch.io markup may have changed")

    OUT.write_text(json.dumps(games, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"wrote {len(games)} games to {OUT}")


if __name__ == "__main__":
    main()
