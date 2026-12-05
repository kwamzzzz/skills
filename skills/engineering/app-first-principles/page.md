# The Checklist page

A private claude.ai page built from `assets/checklist-page.html`. You write the content as JSON, `visualise` adds the pictures, and the template draws it as a one-at-a-time deck: each card a large picture stage beside its words, and saves the user's ticks to the page's database.

## 1. Write the checklist JSON

Save it in the scratchpad as `checklist.json`:

```json
{
  "app": "Example App",
  "mode": "new | retro",
  "summary": "One or two plain sentences: what this page is and the headline finding.",
  "forWhom": "people recording how-to videos on a Mac",
  "platform": "Mac app",
  "date": "5 Dec 2026",
  "parts": [
    {
      "id": "editor", "name": "Video editor", "depth": "deep | light | shared",
      "competitors": ["iMovie", "CapCut", "Descript", "ScreenFlow", "Camtasia"],
      "intro": "optional one line",
      "fundamentals": [
        {"id": "cut", "name": "Cut out the bad bits", "why": "Nobody records it perfectly first time."}
      ],
      "items": [
        {
          "id": "editor-undo", "tier": "baseline | nice", "fundamental": "cut",
          "title": "Undo and redo every change",
          "because": "people experiment while editing, and fear of wrecking their work stops them trying things.",
          "status": "have | half | missing | unproven",
          "evidence": "Retrospective only: what you saw, e.g. 'Undo works after Trim and Split (screenshot 03)'",
          "sketch": {"frame": "window | phone", "title": "Save changes?", "parts": [
            ["text", "My video — Edited"], ["timeline"], ["button", "Save"],
            ["dialog", "Save changes?", ["Save", "Don't save", "Cancel"]]
          ]}
        }
      ],
      "opportunities": [
        {
          "id": "editor-o1", "title": "Captions that are easy to fix",
          "need": "Auto captions get words wrong and fixing them one by one is slow.",
          "count": "Asked for in 31 of 1,200 reviews across 4 apps",
          "quotes": [{"text": "verbatim quote", "stars": 2, "source": "CapCut, App Store (us)", "url": "https://..."}]
        }
      ]
    }
  ],
  "joins": [
    {"id": "join-rec-edit", "title": "Recording → Editor", "because": "after stopping, people expect to start trimming straight away.", "status": "retro only", "flow": ["optional: boxes for the diagram, if the title isn't \"A → B\""]}
  ]
}
```

- Join titles are drawn as a diagram: write them "A → B" (or "A ↔ B" when both ways), or give a `flow` list of box names. The box icon comes from words in the name (record, edit, share/export/video, picture, how-to, transcript, library, sign-in).
- Picture fields (`image`, `hl`, `hlLabel`, `findings`, `mock`, handover `from` / `to` / `gate` / `packets` / `gateNote`, review `countN` …, Part `short`) are written by the `visualise` skill; its `KIT.md` is the reference. `image` paths are relative to the checklist file; the build embeds them.
- Shared pieces go in as a Part with `"depth": "shared"` and no competitors.
- `status` and `evidence` only in a Retrospective. `sketch` is optional: give one to each item that is a screen or dialog people would picture (sign-in, export, save prompt, settings), in a Deep Part or a Shared piece. Sketch parts: `text`, `field`, `password`, `button`, `link`, `toggle`, `timeline`, `image`, `list` (array of lines), `dialog` (title, array of buttons).
- Every word is for the user: plain English, short. The Because starts lower-case and completes the sentence "Because …".

## 2. Build and publish

```bash
python3 <skill>/scripts/build_page.py checklist.json checklist.html
```

It refuses to build and lists the problems if an item has no Because, an Opportunity has fewer than 2 quotes, or a Retrospective item has no status. Fix them and rebuild.

Then, before your first publish in a session, read the artifact server's `guide` (topic `pages`). Publish `checklist.html` with `publish_files` (title "<App> Checklist" or "<App> Retrospective", icon `checklist`), then give the page its database:

```
declare_capabilities(slug, {"db": {}, "user": {}})
```

Publish first, then declare: the page shows "Ticks can't save here" until the declaration lands, and works after a reload. Republishing the same artifact (a corrected checklist) keeps the saved ticks.

## 3. Read the choices

When the user says done: `db_get(slug, "choices/main")`. The document holds `picks` (item id → true/false), `notes` (item id → text), `decided` (item ids they actually answered) and `done`. If the document doesn't exist, they changed nothing: the defaults stand (Baseline, Joins and Shared pieces ticked; Nice to have and Opportunities not; in a Retrospective, everything not ✅ ticked to fix).

If the page couldn't save (no database in their view), they'll say their choices in the chat instead; take them from there.
