#!/usr/bin/env python3
"""Fill the Checklist page template with a checklist JSON file, after checking it.

  build_page.py <checklist.json> <out.html> [--draft]

--draft builds anyway when Deep Part cards still lack pictures (listing them), so a visualise
helper can preview its own cards before the others finish. Never publish a draft.

Fails (exit 1) and lists every problem if an item has no Because, an Opportunity has
fewer than 2 quotes, ids repeat, a Retrospective item has no status, a picture field is
broken (image missing, highlight outside the picture, unknown sketch piece), or a card in
a Deep Part that isn't working has no picture of its own (screenshot or mock): run the
visualise skill first.

Screenshots named in "image" (paths relative to the checklist file) are shrunk and embedded
in the page, so it stays one self-contained file; their width and height fill iw / ih.
"""
import base64
import io
import json
import sys
from pathlib import Path

TEMPLATE = Path(__file__).resolve().parent.parent / "assets" / "checklist-page.html"
STATUSES = {"have", "half", "missing", "unproven"}
PIECES = {"text", "field", "password", "button", "link", "toggle", "timeline", "image", "list", "dialog",
          "keys", "slider", "progress", "menu", "chip", "caption", "face"}
ANIMS = {"pulse", "appear", "press", "glow", "blur", "zoom", "fade", "hard", "slide", "fill"}
CLIPS = {"video", "cut", "silence", "text", "zoom", "blur", "music", "mark"}
MAX_W = 1600


def check_visuals(it, where, base, problems):
    img = it.get("image")
    if img and not img.startswith(("data:", "https://")) and not (base / img).is_file():
        problems.append(f"{where}: image '{img}' not found next to the checklist")
    hl = it.get("hl")
    if hl is not None:
        if not img:
            problems.append(f"{where}: hl needs an image")
        try:
            x, y, w, h = (float(hl[k]) for k in "xywh")
            if not (0 <= x < 1 and 0 <= y < 1 and 0 < w <= 1 and 0 < h <= 1 and x + w <= 1.001 and y + h <= 1.001):
                problems.append(f"{where}: hl must be fractions of the picture (0–1) and stay inside it")
        except (KeyError, TypeError, ValueError):
            problems.append(f"{where}: hl needs x, y, w, h as numbers")
        if not it.get("hlLabel"):
            problems.append(f"{where}: a highlight needs hlLabel, the few words on its tag")
    for f in it.get("findings", []) or []:
        if f.get("k") not in ("ok", "no", "unk") or not f.get("t"):
            problems.append(f"{where}: each finding needs k (ok, no or unk) and t (a short line)")
    m = it.get("mock")
    if m is not None:
        states = [s for s in ("now", "with") if m.get(s)]
        if not states:
            problems.append(f"{where}: mock needs a 'with' state (and 'now' to compare)")
        for s in states:
            st = m[s]
            sc = st.get("screen") or {}
            if not sc.get("parts") and not st.get("timeline"):
                problems.append(f"{where}: mock.{s} needs screen parts or a timeline")
            if sc.get("anim") and sc["anim"] not in ANIMS:
                problems.append(f"{where}: mock.{s}.screen anim '{sc['anim']}' isn't one of {sorted(ANIMS)}")
            for p in sc.get("parts", []):
                if not isinstance(p, list) or not p or p[0] not in PIECES:
                    problems.append(f"{where}: mock.{s} piece {p!r} isn't one of {sorted(PIECES)}")
                    continue
                opts = next((o for o in p[2:] if isinstance(o, dict)), {})
                if opts.get("anim") and opts["anim"] not in ANIMS:
                    problems.append(f"{where}: mock.{s} anim '{opts['anim']}' isn't one of {sorted(ANIMS)}")
            for c in (st.get("timeline") or {}).get("clips", []):
                if c.get("kind", "video") not in CLIPS or not (0 <= c.get("from", 0) < c.get("to", 1) <= 1):
                    problems.append(f"{where}: mock.{s} timeline clip {c} needs kind in {sorted(CLIPS)} and 0 ≤ from < to ≤ 1")


def check(d, base):
    problems, ids = [], set()
    retro = d.get("mode") == "retro"

    def seen(i, where):
        if not i:
            problems.append(f"{where}: missing id")
        elif i in ids:
            problems.append(f"{where}: id '{i}' used twice")
        ids.add(i)

    for k in ("app", "mode", "summary", "parts"):
        if not d.get(k):
            problems.append(f"top level: missing '{k}'")
    for p in d.get("parts", []):
        name = p.get("name", "?")
        funds = {f.get("id") for f in p.get("fundamentals", [])}
        deep = p.get("depth") == "deep"
        if p.get("depth") not in ("deep", "light", "shared"):
            problems.append(f"{name}: depth must be deep, light or shared")
        for it in p.get("items", []):
            where = f"{name} / {it.get('title', '?')}"
            seen(it.get("id"), where)
            if not (it.get("because") or "").strip():
                problems.append(f"{where}: no Because (drop the item or write one)")
            if it.get("tier") not in ("baseline", "nice"):
                problems.append(f"{where}: tier must be baseline or nice")
            if funds and it.get("tier") == "baseline" and it.get("fundamental") not in funds:
                problems.append(f"{where}: fundamental '{it.get('fundamental')}' isn't one of this Part's Fundamentals")
            if retro and it.get("status") not in STATUSES:
                problems.append(f"{where}: Retrospective items need status have, half, missing or unproven")
            if retro and it.get("status") in ("half", "unproven", "have") and not it.get("evidence"):
                problems.append(f"{where}: say what was seen (evidence) for status '{it.get('status')}'")
            check_visuals(it, where, base, problems)
            shown = not (retro and it.get("status") == "have")
            if deep and shown and not (it.get("image") or it.get("mock") or it.get("sketch")):
                problems.append(f"{where}: Deep Part card with no picture of its own (give it an image or a mock: visualise skill)")
        for o in p.get("opportunities", []):
            where = f"{name} / Opportunity {o.get('title', '?')}"
            seen(o.get("id"), where)
            if len(o.get("quotes", [])) < 2:
                problems.append(f"{where}: needs at least 2 real quotes")
    for j in d.get("joins", []):
        where = f"Join {j.get('title', '?')}"
        seen(j.get("id"), where)
        if not (j.get("because") or "").strip():
            problems.append(f"{where}: no Because")
        if retro and j.get("status") not in STATUSES:
            problems.append(f"{where}: needs a status")
        check_visuals(j, where, base, problems)
    return problems


def embed(d, base):
    """Swap each local image path for a shrunk, embedded copy, and record its size."""
    from PIL import Image
    cache = {}
    items = [it for p in d.get("parts", []) for it in p.get("items", [])] + d.get("joins", [])
    for it in items:
        img = it.get("image")
        if not img or img.startswith(("data:", "https://")):
            continue
        if img not in cache:
            im = Image.open(base / img)
            if im.width > MAX_W:
                im = im.resize((MAX_W, round(im.height * MAX_W / im.width)), Image.LANCZOS)
            buf = io.BytesIO()
            im.convert("RGB").save(buf, "JPEG", quality=82, optimize=True)
            cache[img] = ("data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode(), im.width, im.height)
        uri, w, h = cache[img]
        it["image"], it["iw"], it["ih"] = uri, w, h


def main():
    args = [a for a in sys.argv[1:] if a != "--draft"]
    draft = "--draft" in sys.argv
    if len(args) != 2:
        sys.exit(__doc__)
    src, out = Path(args[0]), Path(args[1])
    d = json.loads(src.read_text())
    problems = check(d, src.parent)
    if draft:
        later = [p for p in problems if "no picture of its own" in p]
        problems = [p for p in problems if p not in later]
        if later:
            print(f"Draft: {len(later)} Deep Part cards still have no picture (fine while helpers are working).")
    if problems:
        print("Checklist not built. Fix these first:", *[f"  - {p}" for p in problems], sep="\n")
        sys.exit(1)
    embed(d, src.parent)
    blob = json.dumps(d, ensure_ascii=False).replace("<", "\\u003c")
    title = f"{d['app']} {'Retrospective' if d['mode'] == 'retro' else 'Checklist'}"
    html = TEMPLATE.read_text().replace("__TITLE__", title.replace("<", "")).replace("__CHECKLIST_JSON__", blob)
    out.write_text(html)
    print(f"Built {out}{' (draft)' if draft else ''} ({title}, {len(html) // 1024} KB)")


if __name__ == "__main__":
    main()
