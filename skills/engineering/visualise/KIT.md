# The visual kit

Everything the page can draw on a card's stage, and the data that draws it. These fields sit on the card's item in the page data, next to `title`, `because`, `status` and `evidence`. The renderer is app-first-principles' `assets/checklist-page.html`. Its build script checks every field below and refuses broken ones.

## Which stage a card gets

| Card | Stage | When |
|---|---|---|
| Item | **proof** | It has an `image`: a real screenshot that shows this item |
| Item | **mock** | No image, but a `mock` (or an older `sketch`): how it would work |
| Item | **fallback** | Neither. A generated emblem in the status colour. Fine for Light Parts, but a Deep Part card that isn't working needs proof or a mock |
| Join | **handover** | Always: two boxes, a track, a gate and moving packets of work |
| Opportunity | **review** | Always: a fanned stack of the quotes and the demand count as dots |
| Part | **journey** | Always: the Part's steps as a route that draws in, with the rival apps underneath |
| Finish | **board** | Always: one square per decision |

## Fields for every item

```json
"findings": [
  {"k": "ok",  "t": "Play / Pause works",  "d": "time ran 0:01.9 → 0:03.5"},
  {"k": "unk", "t": "Space and arrow keys", "d": "in the code, not pressed in the test"},
  {"k": "no",  "t": "J-K-L keys",          "d": "missing"}
]
```
`k`: `ok` seen working · `no` seen failing or missing · `unk` not tried. `t` is at most 6 words; `d` is optional. Write 2–4 findings, and only what the evidence says.

## proof

```json
"image": "proof/03-after-split-edited-not-saved.png",
"hl": {"x": 0.448, "y": 0.703, "w": 0.133, "h": 0.052},
"hlLabel": "Plays, but no J-K-L",
"imageAlt": "The editor during the test, with the play controls under the preview"
```
- `image` is a path relative to the checklist file. The build shrinks and embeds it, so the page stays one file.
- `hl` is the box around the point, as fractions of the whole picture (0 is the left or top edge, 1 the right or bottom). Leave a little room around the thing. Draw one box only. Without `hl`, the picture shows with no spotlight.
- `hlLabel` is what the orange tag says: the finding, not the name of the control. "No size or format choice", not "Export window".
- On the page, the screenshot zooms slowly into the box. Everything else dims, the box pulses, and a close-up of the box sits top right.

Check a box before you keep it:
```bash
python3 <visualise>/scripts/check_hl.py proof/03.png 0.448 0.703 0.133 0.052 --label "Plays, but no J-K-L" --out /tmp/hl
```
Open `/tmp/hl-box.png` (the whole screenshot with your box drawn on) and `/tmp/hl-crop.png` (the box, enlarged). The crop must show what the label says.

## mock

A sketched screen, an optional timeline under it, and two states that a **Now / With** switch flips between:

```json
"mock": {
  "labels": ["Now", "With fades"],
  "now":  {"badge": "Now: snaps on and off", "label": "Preview",
           "screen": {"frame": "video", "anim": "hard"},
           "timeline": {"clips": [{"from": 0, "to": 1}], "ends": ["Start", "Your recording", "End"]}},
  "with": {"badge": "Eases in and out", "label": "Preview",
           "screen": {"frame": "video", "anim": "fade"},
           "timeline": {"clips": [{"from": 0, "to": 1}], "ramp": "fade", "ends": ["Fade in", "Your recording", "Fade out"]}}
}
```
- With only `with`, there's no switch. That's the usual case in New mode, where nothing exists yet.
- `badge` is the top-right chip: red in Now, blue in With. `label` is the small mono caption bottom-left.

### screen

`{"frame": "window" | "phone" | "video", "title": "Export", "anim": "<screen anim>", "parts": [ … ]}`

- `window` is a light app window with a title bar. `phone` is a narrow rounded screen. `video` is a dark preview showing a recording; put captions and overlays in its `parts`.
- The screen's `anim` moves the whole screen: `fade` eases in and out, `hard` snaps on and off, `zoom` zooms in, holds and comes back out, `blur` blurs it, `slide` slides it in.

Each piece is `[kind, value, extra, {options}]`:

| kind | value | extra | draws |
|---|---|---|---|
| `text` | words | | a line of text |
| `field` | placeholder | right-hand text | an input box |
| `password` | | | a masked field with "Show" |
| `button` | label | | a button (`{"off": true}` for a greyed-out one) |
| `link` | words | | a blue link |
| `toggle` | label | | a switch (`{"off": true}` for off) |
| `list` | `["line", …]` | | bullet lines |
| `dialog` | title | `["Save", "Don't save", "Cancel"]` | a dialog box, with the first button as the main one |
| `menu` | label | `["MP4", "MOV", "GIF"]` | choice chips, with the first one selected |
| `slider` | label | 0–1 | a slider |
| `progress` | label | 0–1 | a progress bar |
| `keys` | `["J", "K", "L"]` | | keyboard keys |
| `chip` | words | | a small dark pill |
| `caption` | words | | an on-video caption (in `video` frames) |
| `face` | name (optional) | | a round webcam bubble (pair with `{"at": "br"}`) |
| `image` | | | a picture placeholder |
| `timeline` | | | a mini strip of clips |

Options on any piece: `{"hl": true}` draws an orange ring around it, `{"at": "tl" | "tr" | "bl" | "br"}` pins it to a corner of the screen (a face bubble, a badge), and `{"anim": …}` moves it:
- `pulse` gently grows and shrinks
- `appear` fades in, holds and goes
- `press` is a button being pressed
- `glow` is an orange glow
- `blur` blurs it (to show hiding private details)
- `slide` slides it in
- `fill` fills a progress bar or slider

### timeline

```json
"timeline": {"clips": [{"from": 0, "to": 0.3}, {"from": 0.3, "to": 0.42, "kind": "silence", "label": "silence"}, {"from": 0.42, "to": 1}],
             "wave": true, "ramp": null, "head": true, "ends": ["Start", "", "End"]}
```
- Clip `kind`:
  - On the main row: `video` (the default), `cut` (a red hatched gap) and `silence` (dimmed).
  - Small bars on the row above: `text`, `zoom`, `blur`, `music` and `mark`.
  - `from` and `to` run 0–1 along the recording.
- `wave` shows the sound wave. Set `false` to hide it, or `"gaps"` to show quiet stretches.
- `ramp: "fade"` draws fade-in and fade-out ramps.
- `head: false` hides the moving playhead.
- `ends` gives labels under the start, middle and end.

## handover (Joins)

```json
"from": "Editor", "to": "Shared video", "gate": "Save window",
"packets": ["My video", "Size & format"],
"gateNote": "A name, tags and a folder. No size or format choice, and no Show in Finder afterwards.",
"image": "proof/11-export-panel-no-options.png",
"findings": [ … ]
```
- `from` and `to` are 1–2 words each. Without them, they come from the title "A → B". The box icons are picked from the words (record, edit, share, picture, how-to, transcript, library, sign-in).
- `gate` is where the handover happens or breaks, in 1–3 words.
- `packets` names what travels: the first is what gets through, the second is what gets stuck at the gate when the status is half-done. Have: both get through. Missing: nothing leaves. Not proven: nothing moves.
- `gateNote` and `image` describe what was seen at the gate. Both are optional. A handover takes one image: pick the one that shows the gate, and cite any others in the findings.
- `fromNote` and `toNote` are optional small captions under the boxes ("your edit", "a file you can send").

## review (Opportunities)

```json
"countN": 31, "countOf": "4,471", "countApps": ["iMovie", "CapCut", "Final Cut Pro"],
"countMore": "Plus 255 more reviews about titles and text in general."
```
These split the research's `count` sentence. The page shows one dot per person, up to 60 dots. If they're missing, the page tries to read `count` itself.

## Part

`"short": "Video editor"` is the label under the Part's progress bar, at most 2 words. Write it in your patch as `"part:<part id>": {"short": "…"}`.

## Worked mocks

**J-K-L keys** (half-done):
```json
"mock": {"labels": ["Now", "With J-K-L"],
 "now":  {"badge": "Only the Play button", "screen": {"frame": "window", "title": "Editor", "parts": [["image"], ["button", "▶ Play", null, {"anim": "press"}]]}, "timeline": {"clips": [{"from": 0, "to": 1}]}},
 "with": {"badge": "Scan with J, K, L", "screen": {"frame": "window", "title": "Editor", "parts": [["image"], ["keys", ["J", "K", "L"], null, {"anim": "pulse"}], ["text", "J back · K stop · L forward"]]}, "timeline": {"clips": [{"from": 0, "to": 1}]}}}
```

**Cut long silences** (missing):
```json
"mock": {"labels": ["Now", "Silences cut"],
 "now":  {"badge": "Long pauses stay in", "timeline": {"clips": [{"from": 0, "to": 0.25}, {"from": 0.25, "to": 0.4, "kind": "silence", "label": "4 s pause"}, {"from": 0.4, "to": 0.7}, {"from": 0.7, "to": 0.82, "kind": "silence", "label": "3 s pause"}, {"from": 0.82, "to": 1}], "wave": "gaps"}, "screen": {"frame": "video", "parts": [["caption", "…um…"]]}},
 "with": {"badge": "Pauses closed up", "timeline": {"clips": [{"from": 0, "to": 0.3}, {"from": 0.3, "to": 0.66}, {"from": 0.66, "to": 1}]}, "screen": {"frame": "video", "parts": [["caption", "Smooth, no dead air"]]}}}
```

**Blur private details** (missing):
```json
"mock": {"labels": ["Now", "With blur"],
 "now":  {"badge": "Email shows in the video", "screen": {"frame": "window", "title": "Mail", "parts": [["field", "name@example.com", null, {"hl": true}], ["text", "Inbox (3)"]]}},
 "with": {"badge": "Hidden for the whole clip", "screen": {"frame": "window", "title": "Mail", "parts": [["field", "name@example.com", null, {"anim": "blur"}], ["text", "Inbox (3)"]]}, "timeline": {"clips": [{"from": 0, "to": 1}, {"from": 0.2, "to": 0.8, "kind": "blur", "label": "Blur"}]}}}
```

**Show password** (New mode, sign-in):
```json
"mock": {"with": {"badge": "Tap Show to check it", "screen": {"frame": "phone", "title": "Sign in", "parts": [["field", "Email"], ["password", "", null, {"hl": true}], ["button", "Sign in"], ["link", "Forgot password?"]]}}}
```
