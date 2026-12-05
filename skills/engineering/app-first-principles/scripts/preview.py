#!/usr/bin/env python3
"""Screenshot cards of a built Checklist page, so you can look at what the user will see.

  preview.py <checklist.html> <out-dir> [--match TEXT ...] [--phone] [--list]

  --list        print every card (number, type, id, title) and stop
  --match TEXT  only cards whose id or title contains TEXT (repeatable); default: every card
  --phone       also take a 390 px wide phone shot of each card

Uses Google Chrome headless. Shots are named <number>-<type>-<id>.png (and -phone.png).
Shots use the reduce-motion stills (every animation at its end state), so nothing is caught
mid-fade; the live page still moves.
"""
import argparse
import html
import json
import re
import subprocess
import sys
from pathlib import Path

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"


def chrome(*args):
    return subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-prefers-reduced-motion", *args],
                          capture_output=True, text=True, timeout=120)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("page")
    ap.add_argument("out")
    ap.add_argument("--match", action="append", default=[])
    ap.add_argument("--phone", action="store_true")
    ap.add_argument("--list", action="store_true")
    a = ap.parse_args()
    page = Path(a.page).resolve()
    out = Path(a.out).resolve()
    dom = chrome("--virtual-time-budget=3000", "--dump-dom", f"file://{page}?deckmap").stdout
    m = re.search(r'<pre id="deckmap">(.*?)</pre>', dom, re.S)
    if not m:
        sys.exit("Couldn't read the card list: is this a page built by build_page.py?")
    cards = json.loads(html.unescape(m.group(1)))
    if a.list:
        for n, t, i, title in cards:
            print(f"{n:3} {t:9} {i:28} {title}")
        return
    want = [c for c in cards if not a.match or any(s.lower() in (c[2] + " " + c[3]).lower() for s in a.match)]
    out.mkdir(parents=True, exist_ok=True)
    for n, t, i, _ in want:
        name = f"{n:02}-{t}-{i or 'card'}"
        chrome("--window-size=1440,900", "--virtual-time-budget=7000", f"--screenshot={out / (name + '.png')}", f"file://{page}?card={n}")
        if a.phone:
            wrap = out / f".wrap-{n}.html"
            wrap.write_text(f'<body style="margin:0;background:#888"><iframe src="file://{page}?card={n}" '
                            f'style="width:390px;height:844px;border:0;display:block"></iframe></body>')
            chrome("--window-size=600,844", "--virtual-time-budget=7000", f"--screenshot={out / (name + '-phone.png')}", f"file://{wrap}")
            wrap.unlink()
        print(out / (name + ".png"))


if __name__ == "__main__":
    main()
