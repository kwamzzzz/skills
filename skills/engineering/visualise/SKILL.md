---
name: visualise
description: Give every card on a page made for the user a picture they understand at a glance - the real test screenshot with the problem spotlit, an animated before/after sketch of how a missing feature would work, a flow for handovers, a review stack with the demand count. Use when app-first-principles hands over a checklist to illustrate, when the user says "make it visual", "add visuals", "illustrate this" or "I can't picture it", or when a page for the user is mostly text.
---

# Visualise

The user isn't technical and thinks in pictures. On every card the picture is the main event and the words support it. Your job is the **stage**: the large picture area each card has. You choose what it shows and write the data that draws it. The page template does the drawing and the motion.

Everything you can draw is in the kit: [KIT.md](KIT.md). Read it first. It lists the stage types, their fields and the sketch pieces, with worked examples.

## Inputs

- The page data: today, a `checklist.json` from app-first-principles.
- The proof folder next to it: screenshots, plus the evidence log that says what each one shows.
- Your share of the cards. Callers give one helper one Part (or the Joins), so helpers run side by side.

## Steps

1. **Pick each card's stage** using the table in KIT.md. A screenshot that shows the item → `proof`. A feature that's missing or half-done, with nothing on screen to point at → `mock`. A handover → handover fields. A review idea → review fields. Every Part also gets a `short` name of one or two words for the progress bar.

2. **Proof: point at the thing.** Find the screenshot through the evidence ("screenshot 09"), the file names and the evidence log. Open it and look. Choose the region that shows the point of the item, and write:
   - `hl`, the box as fractions of the picture
   - `hlLabel`, at most 5 words that say the finding ("Plays, but no J-K-L")
   - `imageAlt`

   Then run `scripts/check_hl.py` and look at both pictures it makes. The crop must show the thing the label names; if it doesn't, move the box. A screenshot that doesn't show the item is the wrong picture: use a mock instead. A box guessed onto the nearest screenshot misleads them.

3. **Mock: show the behaviour.** Ask what they would *see happen* if this existed, and draw that, not a settings panel.
   - Fades: the frame eases in, with a ramp on the timeline.
   - Cutting silences: silent gaps on the timeline in Now, closed up in With.
   - J-K-L: the keys pulsing while the playhead moves.

   `now` is what the app does today, from the evidence; leave it out in New mode. `with` is how it would work. Each badge names the difference in 6 words or fewer. Build only from the kit's pieces. When the kit can't show something, use the closest pieces and name the gap in your report, so the kit can grow.

4. **Findings.** Turn each card's evidence into 2–4 lines:
   - `ok` seen working
   - `no` seen failing or missing
   - `unk` not tried

   Each line has a short title (6 words at most) and a detail. Use only what the evidence says.

5. **Handovers and review ideas.** Fill the fields KIT.md lists:
   - handovers: from, to, gate, packets, gateNote, and the screenshot at the gate
   - review ideas: the count split into number, total, apps and the rest

6. **Write your patch** as `visuals-<part id>.json`: `{"<card id>": {fields…}, "part:<part id>": {"short": "…"}}`. Check all IDs and fields before saving. If a patch is rejected, correct the patch and retry against the unchanged original. The caller merges patches with `scripts/merge.py <checklist.json> visuals-*.json`.

7. **Look at every card you made.**
   - Build the page with the caller's build script. Merge your patch into a private copy of the checklist first (`cp checklist.json mine.json`, then `merge.py mine.json visuals-<part>.json`). For app-first-principles, build with `scripts/build_page.py mine.json mine.html --draft`. It rejects broken picture fields; `--draft` lets other helpers' unfinished cards through.
   - Screenshot your cards with its `scripts/preview.py checklist.html <out> --match <id> --match <id>…` (one id per `--match`), plus `--phone` for a few.
   - Open each shot and ask: would the user get it in two seconds, without reading? Fix any that fail that test.

**Done when** every card in your share has its stage filled, every highlight is verified against its crop, every mock shows the behaviour (not just a screen), the build passes, and you have looked at each card's screenshot. Report the patch file, any kit gaps, and any card where the honest picture is the fallback, with the reason.

## Rules

- **The picture must tell the truth.** Findings, Now states and highlights come only from the evidence. A sketch of how a feature *could* work is labelled a sketch; the template's "Sketch" tag does that.
- Write in plain words. Labels and badges are for the user, not developers.
- Colours, fonts and motion belong to the template. Data never carries styling.
