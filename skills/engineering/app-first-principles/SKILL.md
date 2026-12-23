---
name: app-first-principles
description: Before an app or a major feature is built, work out from first principles everything it must have so the basics are never missed (forgot password, save state, undo, export...), plus the unmet needs real users complain about in reviews of rival apps, and get the user's approval on a visual checklist page. Use when the user asks to build a new app ("build me a ... app"), add a major feature ("add video export"), asks "what am I missing", "first principles", "baseline", or wants a retrospective of an app that already exists, and at the end of any app build as the final check. Not for small tweaks to one screen.
---

# App first principles

The user is not technical. When an AI builds their apps it gets the hard parts right and misses the obvious ones: a sign-in with no "Forgot password?", an editor whose Save button doesn't light up. They shouldn't have to catch those. This skill catches them before the build, by reasoning from what the people using the app are trying to do, checking what the leading apps of that kind all do, and mining reviews for what users wish those apps did.

Use the words in [GLOSSARY.md](GLOSSARY.md) exactly: **Fundamentals**, **Baseline**, **Because**, **Nice to have**, **Opportunity**, **Part**, **Joins**, **Shared piece**, **Checklist**, **Retrospective**, **Proven**, **Library**.

## Pick the mode

- **New**: nothing is built yet (a new app, or a major feature not yet started). The Checklist becomes the build plan.
- **Retrospective**: the app or feature exists. Same Checklist, but every item is marked ✅ have it, ⚠️ half-done, ❌ missing or "in code, not proven". The end-of-build check is a Retrospective, run automatically when a build finishes.

## 1. Ask about the app

Ask at most 4 questions, in one message, each with your suggested answer so the user can just say "yes":

1. Who it's for (e.g. "TikTok creators making 30-second clips").
2. Phone, desktop or web.
3. What makes it different from the apps that already exist.
4. Anything they already know they want.

End with: "Say **go deeper** if you want more questions first." If they do, ask about budget of effort, offline use, sharing, accounts and anything their answers left open, again with suggested answers.

In a Retrospective, answer what you can from the app itself (README, CLAUDE.md, FEATURES.md, specs, git log) and ask only what's left.

## 2. Split into Parts

If one familiar kind of app describes it ("a habit tracker"), it is one Part. If not, split it into Parts, each a kind with well-known leading apps (e.g. a screen-recording app = video editor + screen recorder + screenshot markup + how-to maker + transcription + library). A Part with no comparable apps (the novel bit) is judged only on Fundamentals and Joins.

Mark each Part **Deep** (full research, Opportunities, sketches) or **Light** (Baseline only). Propose the depths: the Parts the user cares about or knows least about go Deep. They can change them on the page.

Also list the **Shared pieces** the app needs. Read each one's Library file; these are fixed rules, never re-researched:

- Sign-in or accounts: [library/pieces/sign-in.md](library/pieces/sign-in.md)
- Anything the user edits and could lose: [library/pieces/saving.md](library/pieces/saving.md)

When you find a new Shared piece (settings, file import, notifications...), write its file after the Checklist is approved, in the same shape.

## 3. Research each Part

For each Part, check the Library first: `library/kinds/<kind>.md` in the live skill folder (`~/.claude/skills/app-first-principles/`). If it exists and its `researched:` date is under 6 months old, reuse it and only research what this app adds. Otherwise research it, as below. Research each Deep Part yourself using this section and [research.md](research.md). Only if the user has authorised separate agents for this work may you delegate Parts within the agreed limit. Merge the results.

1. **Leading apps**: the 5 most-reviewed apps of that kind on the platforms that matter, plus any the user named. How to find them: [research.md](research.md).
2. **Fundamentals**: the 4–8 jobs the person is trying to get done, in their words, in the order they do them (for a video editor: bring clips in, cut out the bad bits, put them in order, add music and text, export, share). Fundamentals come from the person's situation, not from feature lists.
3. **Baseline**: what all or nearly all the leading apps do to serve those Fundamentals. Write each item as behaviour the person sees, so it can be tested: "Delete removes only the part you selected", not "Delete". Include the behaviour people expect without thinking about it (the frame you see is where Split cuts; the exported video matches the preview; cuts don't pop). Every item gets a **Because** that names the Fundamental and the human reason ("Undo: because people experiment while editing, and fear of wrecking their work stops them trying things"). If you can't write the Because, drop the item. Include the unglamorous items AI builds forget: empty states, error messages, loading and progress, cancel, keyboard shortcuts, what happens on quit, accessibility, first-run.
4. **Nice to have**: what only some leading apps do and users wouldn't call the app broken without.
5. **Opportunities** (Deep Parts only): needs the leading apps don't meet, mined from real reviews. At most 8, ranked by how often they come up, each with 2–3 real quotes, star ratings and links. No quote, no Opportunity: an invented need is a guess. Method and scripts: [research.md](research.md).

Then the **Joins**: for each place one Part hands over to another, what the person expects to happen ("the recording opens straight in the editor; nobody hunts for the file"). Write each as a checklist item with a Because.

The step is done when every Part has Fundamentals, a Baseline where every item has a Because, and (if Deep) Opportunities with quotes; and every Join is listed.

## 4. Retrospective only: check the app

Run the app as a separate test copy with its own data (many of the user's apps have a dev build or bundle id for this), never the real one. Save proof with `show-proof` (a screenshot, or the command and output, in the Evidence Bank).

1. **Use it for real first.** Before checking items one by one, do the person's whole job start to finish with realistic content, the way they would: for a video editor, cut two mistakes out of a 90-second recording, add a title, change the speed, save, export, then open the exported file and check it (`ffprobe`, play it, count its frames). Try the obvious next move at every step (Split twice then Delete; Undo straight after adding something). Every surprise is a finding. This is where the serious bugs hide: crashes, the wrong part deleted, cut material still in the file.
2. **Then check every Baseline item, Join and Shared piece rule.** The code and docs tell you where to look, never whether it works. Prove each in the running app: its verify skill (`.claude/skills/verify-*`) if it has one, its verification doc, Playwright for web apps, computer use or accessibility scripting for native apps. Do the drags and the keyboard shortcuts too: if another window is in front, bring the test copy forward.
3. **An item about every case needs every case tried.** For "every change lights up Save", list every kind of change the app offers from its code (trim, crop, split, text, font, speed, volume…) and try each one. One untried case means it can't be ✅.
4. **Proof must be fresh.** A test log or screenshot from before the latest change to that feature's code doesn't count: run it again.
5. **Mark each item:** ✅ Proven working today; ⚠️ half-done (say exactly what fails, e.g. "Save lights up after Split but not after Trim"); ❌ missing; or "in code, not proven" when you couldn't drive it, with the reason. Never ✅ from code alone: unproven ticks are the exact problem this skill exists to stop. Bugs found in step 1 go on the Checklist as ⚠️ items under the Fundamental they break.

Work the Shared piece rules hardest: they are where the obvious misses hide.

## 5. Picture every card, then build the Checklist page

The user isn't technical and needs to see each item, not read about it. Every card on the page has a large picture area, its **stage**:
- the real test screenshot with the problem spotlit
- an animated before / after sketch of how a missing feature would work
- a flow for each Join
- a stack of review quotes with the demand count

1. **Write the checklist JSON** ([page.md](page.md)), with the proof folder next to it.
2. **Hand it to the `visualise` skill.** Work through each Deep Part, the Light and Shared Parts together, then the Joins. Do this yourself unless the user explicitly asks you to delegate this stage. Stay within the approved limit. For each group use:
   - the `visualise` skill's path
   - the checklist and proof paths
   - its Parts
   - the build and preview commands below

   Each writes a `visuals-<part>.json` patch. Merge them with `visualise/scripts/merge.py checklist.json visuals-*.json`.
3. **Build:** `python3 <skill>/scripts/build_page.py checklist.json checklist.html`. It refuses to build if a picture field is broken, or if a Deep Part card that isn't working has no screenshot or sketch of its own.
4. **Look before you publish.** Run `scripts/preview.py checklist.html <out> --phone` and open the shots: one Part title card, three items, a review idea, a Join and the finish card, at laptop and phone size. Fix anything you wouldn't understand in two seconds.

The page template shows one card at a time, picture on the left and words on the right, with big answer buttons and keyboard keys. Progress shows on top and there's a clear finish. The style is a calm blue-grey with one blue accent, and no pink or purple. Every word is plain English.

Give the user the link and say: "Answer each card (tap, or press the key shown), add notes, then say **done** here."

## 6. Read the choices and save them

When they say done, read their choices from the page's database (page.md says how). Then:

1. Write `BASELINE.md` in the app's project folder, in the shape in [baseline-format.md](baseline-format.md). It lists every ticked item with its Because. This file is the definition of done for the build. Commit it if the app is a git repo and the user commits there.
2. Save new or refreshed research to `library/kinds/<kind>.md` in the live skill folder, with `researched: <today>`, the leading apps, Fundamentals, Baseline and Nice to have (Opportunities too, with their quotes).
3. New Shared pieces: write their files (step 2).

## 7. Hand off to the build

- In New mode, the build works from `BASELINE.md`. Every ticked item is required. A lean or minimal-build approach (such as `lean-build`) may cut anything that isn't on it, and nothing that is: each item has a Because and the user approved it.
- If the app has a verify skill or feature map, add the ticked items to it, so they get proved like everything else.
- When the build finishes, run this skill again as a Retrospective against `BASELINE.md`, with the build's context (what was built, what was skipped). Report in plain English what's ✅, ⚠️ and ❌, and fix the ⚠️ and ❌ before calling the build done.
