#!/usr/bin/env python3
"""
Télécharge 5 photos libres (Wikimedia Commons) de monuments peu évidents
dans 5 grandes villes du monde pour la section 3 du quiz.
"""

import json
import urllib.parse
import urllib.request
from pathlib import Path

OUT_DIR = Path("/Users/matthieugd/Sources/tradle/monuments")
OUT_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {"User-Agent": "TradleQuizMaker/1.0 (personal quiz; https://example.org)"}

TARGETS = [
    ("monument_1.jpg", "wiki", "Hundertwasserhaus"),
    ("monument_2.jpg", "wiki", "Museo Soumaya"),
    ("monument_3.jpg", "commons", "File:The Interlace Singapore.jpg"),
    ("monument_4.jpg", "wiki", "Dancing House"),
    ("monument_5.jpg", "commons", "File:Mode Gakuen Cocoon Tower in the evening with blue sky Tokyo Japan.jpg"),
]


def fetch_json(url):
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def get_commons_thumb_url(title):
    params = urllib.parse.urlencode({
        "action": "query",
        "titles": title,
        "prop": "imageinfo",
        "iiprop": "url",
        "iiurlwidth": 1600,
        "format": "json",
    })
    data = fetch_json(f"https://commons.wikimedia.org/w/api.php?{params}")
    pages = data.get("query", {}).get("pages", {})
    for page in pages.values():
        infos = page.get("imageinfo", [])
        if infos:
            return infos[0].get("thumburl") or infos[0].get("url")
    return None


def get_wiki_lead_image_url(article_title):
    params = urllib.parse.urlencode({
        "action": "query",
        "titles": article_title,
        "prop": "pageimages",
        "pithumbsize": 1600,
        "format": "json",
    })
    data = fetch_json(f"https://en.wikipedia.org/w/api.php?{params}")
    pages = data.get("query", {}).get("pages", {})
    for page in pages.values():
        thumb = page.get("thumbnail", {})
        if thumb.get("source"):
            return thumb["source"]
    return None


def main():
    for filename, source, title in TARGETS:
        url = get_commons_thumb_url(title) if source == "commons" else get_wiki_lead_image_url(title)
        if not url:
            raise RuntimeError(f"URL introuvable pour {title}")
        req = urllib.request.Request(url, headers=HEADERS)
        out_path = OUT_DIR / filename
        with urllib.request.urlopen(req, timeout=30) as resp:
            out_path.write_bytes(resp.read())
        print(f"OK : {out_path}  <--  {title}")


if __name__ == "__main__":
    main()
