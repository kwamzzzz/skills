#!/usr/bin/env python3
"""Find leading apps and pull their user reviews, to mine Opportunities.

Commands (all print one JSON object per line):
  reviews.py find "video editor" [--mac] [--country us]   top apps on the App Store by number of ratings
  reviews.py apple <app id> [--countries us,gb,ca,au] [--wishes]   App Store reviews (iPhone or Mac app)
  reviews.py play-find "video editor"                       top Google Play apps (needs google-play-scraper)
  reviews.py play <package id> [--count 400] [--wishes]     Google Play reviews (needs google-play-scraper)
  reviews.py hn "video editor wish" [--count 100]           Hacker News comments

--wishes keeps only reviews of 3 stars or fewer, or any review that asks for something
("wish", "please add", "missing", "no way to", ...). Those are where Opportunities hide.
"""
import argparse
import html
import json
import re
import sys
import urllib.parse
import urllib.request

UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 14_0) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Safari/605.1.15"}
WISH = re.compile(
    r"\b(wish|please add|pls add|would love|would be (nice|great)|missing|lacks?|no way to|"
    r"can'?t (even )?(find|add|change|export|save|undo)|cannot|doesn'?t (let|allow|have)|"
    r"should (have|be able|let|allow)|needs? (a|an|to|more|better)|feature request|if only|"
    r"add (a|an|the|support|option)|option to|ability to|bring back)\b",
    re.I,
)


def get(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode("utf-8"))


def out(obj):
    print(json.dumps(obj, ensure_ascii=False))


def is_wish(stars, text):
    return (stars is not None and stars <= 3) or bool(WISH.search(text or ""))


def find(term, mac, country):
    entity = "macSoftware" if mac else "software"
    q = urllib.parse.urlencode({"term": term, "entity": entity, "country": country, "limit": 25})
    apps = get(f"https://itunes.apple.com/search?{q}")["results"]
    apps.sort(key=lambda a: a.get("userRatingCount", 0), reverse=True)
    for a in apps:
        out({"source": "apple", "id": a["trackId"], "name": a["trackName"], "ratings": a.get("userRatingCount", 0),
             "stars": a.get("averageUserRating"), "seller": a.get("sellerName"), "url": a.get("trackViewUrl")})


def apple(app_id, countries, wishes):
    for cc in countries:
        page_url = f"https://apps.apple.com/{cc}/app/id{app_id}?see-all=reviews"
        for page in range(1, 11):  # the feed stops at page 10 (50 reviews a page)
            try:
                feed = get(f"https://itunes.apple.com/{cc}/rss/customerreviews/page={page}/id={app_id}/sortby=mostrecent/json")
            except Exception:
                break
            entries = feed.get("feed", {}).get("entry", [])
            if isinstance(entries, dict):
                entries = [entries]
            reviews = [e for e in entries if "im:rating" in e]
            if not reviews:
                break
            for e in reviews:
                stars = int(e["im:rating"]["label"])
                text = f'{e["title"]["label"]}. {e["content"]["label"]}'
                if wishes and not is_wish(stars, text):
                    continue
                out({"source": f"App Store ({cc})", "app": app_id, "stars": stars, "text": text,
                     "date": e.get("updated", {}).get("label", "")[:10], "url": page_url})


def play_module():
    try:
        import google_play_scraper
        return google_play_scraper
    except ImportError:
        sys.exit("google-play-scraper is not installed. Run once:\n"
                 "  python3 -m venv ~/.cache/app-first-principles/venv && "
                 "~/.cache/app-first-principles/venv/bin/pip install google-play-scraper\n"
                 "then run this script with ~/.cache/app-first-principles/venv/bin/python")


def play_find(term):
    gps = play_module()
    for a in gps.search(term, n_hits=10, lang="en", country="us"):
        out({"source": "google play", "id": a["appId"], "name": a["title"], "stars": a.get("score"),
             "installs": a.get("installs"), "url": f'https://play.google.com/store/apps/details?id={a["appId"]}'})


def play(app_id, count, wishes):
    gps = play_module()
    token, got = None, 0
    while got < count:
        batch, token = gps.reviews(app_id, lang="en", country="us", sort=gps.Sort.MOST_RELEVANT,
                                   count=min(200, count - got), continuation_token=token)
        if not batch:
            break
        got += len(batch)
        for r in batch:
            if wishes and not is_wish(r["score"], r["content"]):
                continue
            out({"source": "Google Play", "app": app_id, "stars": r["score"], "text": r["content"],
                 "date": str(r["at"])[:10], "url": f"https://play.google.com/store/apps/details?id={app_id}&showAllReviews=true"})
        if token is None:
            break


def hn(query, count):
    q = urllib.parse.urlencode({"query": query, "tags": "comment", "hitsPerPage": min(count, 1000)})
    for h in get(f"https://hn.algolia.com/api/v1/search?{q}")["hits"]:
        text = html.unescape(re.sub(r"<[^>]+>", " ", h.get("comment_text") or ""))
        out({"source": "Hacker News", "stars": None, "text": text.strip(), "date": (h.get("created_at") or "")[:10],
             "url": f'https://news.ycombinator.com/item?id={h["objectID"]}'})


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    f = sub.add_parser("find"); f.add_argument("term"); f.add_argument("--mac", action="store_true"); f.add_argument("--country", default="us")
    a = sub.add_parser("apple"); a.add_argument("id"); a.add_argument("--countries", default="us,gb,ca,au"); a.add_argument("--wishes", action="store_true")
    pf = sub.add_parser("play-find"); pf.add_argument("term")
    pl = sub.add_parser("play"); pl.add_argument("id"); pl.add_argument("--count", type=int, default=400); pl.add_argument("--wishes", action="store_true")
    h = sub.add_parser("hn"); h.add_argument("query"); h.add_argument("--count", type=int, default=100)
    args = p.parse_args()
    if args.cmd == "find":
        find(args.term, args.mac, args.country)
    elif args.cmd == "apple":
        apple(args.id, args.countries.split(","), args.wishes)
    elif args.cmd == "play-find":
        play_find(args.term)
    elif args.cmd == "play":
        play(args.id, args.count, args.wishes)
    elif args.cmd == "hn":
        hn(args.query, args.count)


if __name__ == "__main__":
    main()
