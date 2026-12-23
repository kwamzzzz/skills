---
name: house-style
description: "A house style for every web app you build - the rules your apps always follow (consistency, polish, no stacked versions, shared pieces, no needless polling) and the bugs that must never ship again. Use when the user says \"set up house style\" (new or existing app: writes the rules file into the repo), \"house style check\" (while building: checks what changed), \"house style audit\" or \"run preflight\" (app done: every rule across the whole app), or when the user reports a new \"this should never happen\" bug or a new standing rule and asks to add it."
---

# House style

The rules every app the user builds follows. Each rule was added after the problem turned up in a real app or set it as a standing rule. One list serves three moments: the start of an app, while it is being built, and when it is done. The rules live only here; anything copied into an app is generated from this file.

## 1. Set up house style (start of an app, or an existing app)

1. Read the app's existing `CLAUDE.md` and `AGENTS.md` if they exist. Never overwrite them; add or replace only the `## House style` section, marked with `<!-- house-style:start -->` and `<!-- house-style:end -->` so it can be refreshed later.
2. In that section write, in plain words:
   - One line per rule below (its **Rule** sentence, shortened), numbered to match this file.
   - A **Use these first** list of the app's shared pieces: search `src/components` and `src/lib` for the cards, dialogs, confirmations, lists, pickers and format helpers already used on more than one screen, one line each with its path and what it is for. If the app is new, start the list empty and add to it as pieces are built.
   - One line: "Before building anything that might already exist, check Use these first. After a change, run a house style check."
3. Put the same section in both files so Claude Code reads `CLAUDE.md` and Codex reads `AGENTS.md`. If the app is on Lovable, also offer to paste the rules into its project knowledge.
4. To refresh an app after rules change here, regenerate only the marked section.

## 2. House style check (while building)

Fast, and scoped to what changed:
1. Find the changed files: `git diff --name-only` against the last commit (or the branch's base when on a feature branch).
2. Run the **Detect** code steps of every rule, limited to those files. Also check that anything new which already exists in **Use these first** reused it rather than building a copy.
3. Open only the screens those files affect in the browser and confirm them.
4. Fix what fails with the rule's **Standard fix**, add any new shared piece to **Use these first**, and report in a few lines: what was checked, what was fixed, what couldn't be verified.

## 3. House style audit (the app is done, or "run preflight")

The full pass:
1. Identify how the app is styled (plain CSS, CSS modules, Tailwind, a component library) and how it's served (find the dev command in `package.json`).
2. For every rule below, run its **Detect** steps across the whole app in code first, then confirm in the running app in the browser, at phone width and at 2000px.
3. Fix violations with the rule's **Standard fix**. Apply it globally (base element rule, shared component, or theme config) so future screens inherit it. Don't patch one screen at a time.
4. Refresh the app's `## House style` section (step 1) so **Use these first** matches what now exists.
5. Report results as a table with one row per rule: pass, fail (fixed), or couldn't verify, plus where the problem was. Say which browsers you actually verified in. Don't claim Safari or Firefox results you didn't see.

## Adding a new rule

When the user reports a bug or sets a standing rule:
1. Restate it as a rule in one line and confirm it with the user if it's ambiguous.
2. Append it below as the next numbered rule, using the same four headings: **Rule**, **Why**, **Detect**, **Standard fix**.
3. Make Detect concrete: a grep pattern, a selector, or a browser-console snippet that returns failures.
4. Make the Standard fix stack-agnostic where possible, with a plain CSS version and a Tailwind version when they differ.
5. Note the app and date where it was found.
6. Tell the user which apps have a `## House style` section that now needs refreshing.

---

## The rules

### 1. Dropdown arrows sit neatly inside `<select>` boxes

*Found in Health Vault, 2026-10-06. The browser's native arrow hugged the right edge in the filter bar and the profile form.*

**Rule:** Every boxed `<select>` uses a custom chevron 12px from the right edge, with 34px right padding so the text never runs under it. The box keeps its existing height, border and radius.

**Why:** Native arrows are placed differently by each browser and often look jammed against the border.

**Detect:**
- Code: find every `<select` and the CSS that styles `select`. Flag selects with no `appearance: none`, and rules that set a `background:` shorthand on a select *after* the chevron rule (the shorthand wipes `background-image`).
- Browser: on every page with a select, run:
  ```js
  [...document.querySelectorAll('select')].filter(s => {
    const c = getComputedStyle(s)
    return c.appearance !== 'none' || !c.backgroundImage.includes('svg') || parseFloat(c.paddingRight) < 30
  }).map(s => s.outerHTML.slice(0, 120))
  ```
  An empty array means pass. Deliberately borderless "text-style" selects can be exempt; note them in the report.

**Standard fix:** one global rule targeting the element (not a page class), so future selects inherit it:
```css
select:not(.bare-select) { /* exempt any intentionally borderless select class */
  -webkit-appearance: none; appearance: none; padding-right: 34px;
  background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='12' height='12' viewBox='0 0 24 24' fill='none' stroke='%2364748b' stroke-width='2.5' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='m6 9 6 6 6-6'/%3E%3C/svg%3E");
  background-repeat: no-repeat; background-position: right 12px center;
}
```
Use longhands (`background-color`, `background-image`), not a `background:` shorthand, on selects elsewhere. Tailwind: `appearance-none bg-no-repeat bg-[position:right_12px_center] pr-9 bg-[url(...)]` applied via a base-layer `select` rule in the global CSS, not per-element classes.

### 2. Every state colour is on brand (no stray focus rings, glows or outlines)

*Found in Medfolio, 2026-10-07. A yellow focus band (`--focus`, 3px outline plus a contrasting box-shadow) wrapped buttons and fields. It came from a generic accessibility default and matched nothing in the palette.*

**Rule:** Every colour the app shows comes from its brand tokens. That includes interaction states, which are easy to miss: focus rings, outlines, glows, hover and active fills, selection highlight, caret, autofill background, validation borders, scrollbars, toasts and the picker or overlay chrome. Accessibility defaults are allowed only after they're restyled in a brand colour that still has at least 3:1 contrast against the surfaces around it.

**Why:** State styles only show up when someone tabs, taps, selects or makes an error, so a stray colour can ship unnoticed. One off-palette ring makes a calm, trustworthy UI look broken.

**Detect:**
- Code: list every literal colour outside the token block, then review each one:
  ```bash
  grep -rnE '#[0-9a-fA-F]{3,8}\b|rgba?\(|hsla?\(|\b(yellow|gold|orange|cyan|magenta)\b' src --include='*.css' --include='*.tsx' --include='*.ts' | grep -v 'tokens\|:root'
  ```
  Also check every `:focus`, `:focus-visible`, `:hover`, `:active`, `::selection`, `caret-color`, `:-webkit-autofill`, `outline` and `box-shadow` rule. Each one should use `var(--brand-token)`, not a literal or a token that's missing from the palette.
- Browser: tab through every page in light and dark mode, open each dialog, and trigger a validation error. Then run this in the console, which lists any focus or outline colours on the page:
  ```js
  const seen = new Set(); document.querySelectorAll('*').forEach(el => { const c = getComputedStyle(el);
    if (c.outlineStyle !== 'none' && parseFloat(c.outlineWidth)) seen.add('outline ' + c.outlineColor);
    if (c.boxShadow !== 'none') seen.add('shadow ' + c.boxShadow) }); [...seen]
  ```
  Compare each colour against the palette. Anything that isn't a brand token fails.

**Standard fix:** define the state colours once in the token block (`--focus-ring: var(--color-accent)` and so on), and point every global state rule at those tokens: `:focus-visible { outline: 2px solid var(--focus-ring); outline-offset: 2px; }`, `::selection { background: color-mix(in srgb, var(--color-accent) 30%, transparent); }`, `caret-color: var(--color-accent)`. Delete any leftover generic-default tokens such as `--focus: yellow`. In Tailwind, set `ringColor.DEFAULT` and `outlineColor` in the theme to the brand token, and remove any `ring-yellow-*` or `ring-amber-*` utilities.

### 3. Side panels can be collapsed and resized

*Requested for Medfolio, 2026-10-07.*

**Rule:** Every persistent side panel (navigation sidebar, detail or preview pane, filter rail) can be collapsed to a slim rail or hidden, and resized by dragging its edge, accordion-style. The choice is remembered per device. Grouped content inside a panel (sections, filters, long lists) folds up like an accordion, so people open only what they need.

**Why:** Fixed panels waste space on laptops and crowd the content people came for. Letting people fold away and resize what they don't need makes dense screens (results, records) usable on any width.

**Detect:**
- Code: find every fixed-width side column (`grid-template-columns: 248px …`, `width: 320px` on `aside`/`nav`/detail panes). Each needs a collapse control (`aria-expanded`), a drag handle (`role="separator"` with `aria-orientation="vertical"`, `aria-valuenow`, and arrow-key support), and a saved width.
- Browser: on each screen with a side panel, check that it collapses, re-expands, drags to a new width within sensible min/max limits, keeps the new width after reload, and works from the keyboard.

**Standard fix:** one shared `ResizablePanel` or `useCollapsible` building block that every panel uses. It drives the panel width with a CSS variable (`--sidebar-w`) clamped between a minimum and maximum, collapses to an icon rail of about 64px, saves the choice in localStorage (wrapped in try/catch), and animates with `transition: width .2s` turned off under `prefers-reduced-motion`. Sections inside panels use `<details>`/`<summary>`, or a button with `aria-expanded` that controls the region.

### 4. Breadcrumbs wherever pages nest

*Requested for Medfolio, 2026-10-07.*

**Rule:** Any page more than one level deep (a detail, an edit form, a settings or profile sub-tab, a document inside a category) shows a breadcrumb trail, for example `Results › Vitamin D3 › Edit`. Every step except the current page is a link, and the current page is marked `aria-current="page"`. Top-level pages don't need one.

**Why:** People arrive at deep pages from links, search and feedback replays, and need to see where they are and step back up without relying on the browser's back button.

**Detect:**
- Code: list the routes with a parameter or sub-path (`/results/:id/edit`, `/profile/insurance`, `?r=`, `?d=`). Each needs a breadcrumb in its page header.
- Browser: open each deep page straight from its URL and check the trail is present, correct and clickable, collapses sensibly on phones (show only the parent link as `‹ Parent`), and sits in a `nav aria-label="Breadcrumb"` with an ordered list.

**Standard fix:** one `Breadcrumbs` component that takes `[{ label, to? }]` and lives in the shared page header, so every deep page passes its trail instead of hand-building back links. On phones, collapse to the parent link only.

### 5. No accent side-stripes on cards, banners or notes

*Found in Medfolio, 2026-10-07. Announcement banners, feedback replies and a Help note had a thick coloured bar down their left edge, which looked cheap in a premium app and squeezed the text on phones.*

**Rule:** Never mark a card, banner, callout or quote with a thick coloured border on one side (`border-left`/`border-inline-start` of 2px or more, or an inset box-shadow doing the same). Show its tone with a soft tinted surface, a hairline border in the same tint, and a small tinted icon tile instead. Plain 1px neutral dividers between cells are fine.

**Why:** Side stripes read as a dated, template look, and on narrow screens they eat width the text needs.

**Detect:**
- Code: `grep -nE "border-(left|inline-start)(-width)?:\s*([2-9]|[1-9][0-9])px|box-shadow:\s*inset\s+([2-9]|[1-9][0-9])px" <css files>`. Every hit fails unless it's a deliberate non-callout use (note it in the report).
- Browser:
  ```js
  [...document.querySelectorAll('body *')].filter(e => { const c = getComputedStyle(e); const l = parseFloat(c.borderLeftWidth), r = parseFloat(c.borderRightWidth); return l >= 2 && l > r + 1 }).map(e => e.className)
  ```
  An empty array means pass.

**Standard fix:**
```css
.callout {
  --tone: var(--color-accent);
  border: 1px solid color-mix(in srgb, var(--tone) 22%, var(--color-divider));
  background: color-mix(in srgb, var(--tone) 7%, var(--color-card));
  border-radius: 16px;
}
.callout-icon { padding: 8px; border-radius: 11px; background: color-mix(in srgb, var(--tone) 15%, transparent); }
```
Set `--tone` per variant (info, success, warning) instead of changing a stripe colour. On phones, let the text take the full width and put any button underneath it.

### 6. Tapping or opening something never draws a focus ring (Apple-style focus)

*Found in Medfolio, 2026-10-07. On iPhone, opening the account sheet and the Add record dialog drew a hard blue ring around the first item (the account row, the "Choose Files" button), as if someone had tabbed there with a keyboard.*

**Rule:** Focus rings are for keyboard users only. On touch, follow Apple's pattern:
- Opening a dialog, sheet or menu focuses the container itself, not its first control. Only on a device with a mouse and keyboard may it jump to the first *typing* field (never a file picker, checkbox, button or link).
- A field being typed in shows an accent border plus a soft 3px halo in the same tint, whatever moved focus there. No hard 2px ring around text fields.
- Tapped rows and buttons show a brief pressed tint (`:active`), not a ring. Turn off the grey WebKit tap flash.
- Keyboard focus (`:focus-visible` on buttons, links and rows) keeps a clear brand-coloured ring (rule 2).

**Why:** `showModal()`, `autoFocus` and `.focus()` all move focus with code, and Safari treats that as keyboard focus. It draws the ring on whatever the first control happens to be, and may pop up the keyboard. It looks like a selection bug, and native iOS apps never do it.

**Detect:**
- Code: find every `showModal(`, `autoFocus`/`autofocus` and `.focus(` call. Each one that runs on open must target the dialog itself on touch, or a text field on fine-pointer devices only. Also flag `:focus` rules that draw an outline on buttons or links, a missing `-webkit-tap-highlight-color: transparent`, and text-field focus styled with a thick `outline`.
- Browser: at phone width, open every dialog, sheet and menu, then run:
  ```js
  const a = document.activeElement, c = getComputedStyle(a);
  ({ el: a.tagName + (a.type ? `[${a.type}]` : ''), outline: c.outlineStyle + ' ' + c.outlineWidth })
  ```
  Pass if `el` is `DIALOG` (or the sheet container) and the outline is `none`. To simulate touch on desktop, override `matchMedia` to return `{ matches: false }` before opening. On a real iPhone, check that no ring appears and no keyboard pops up until a field is tapped.

**Standard fix:**
```js
// One helper every dialog/sheet uses right after showModal().
export function focusQuietly(d) {
  const field = matchMedia('(hover: hover) and (pointer: fine)').matches
    ? d.querySelector('input:not([type=file]):not([type=checkbox]):not([type=radio]):not([disabled]), textarea:not([disabled])')
    : null
  ;(field ?? d).focus({ preventScroll: true })   // give the <dialog> tabIndex={-1}
}
```
```css
html { -webkit-tap-highlight-color: transparent; }
dialog:focus, dialog:focus-visible, [tabindex='-1']:focus { outline: none; }
:focus-visible { outline: 2px solid var(--focus-ring); outline-offset: 2px; }   /* keyboard only */
input:not([type=file]):not([type=checkbox]):not([type=radio]):focus, textarea:focus {
  outline: none; border-color: var(--color-accent);
  box-shadow: 0 0 0 3px color-mix(in srgb, var(--color-accent) 18%, transparent);
}
.row:active, .btn:active { background: color-mix(in srgb, var(--color-text) 7%, transparent); }
```
Tailwind: `focus:outline-none focus-visible:ring-2 focus-visible:ring-brand` on buttons and links; `focus:border-brand focus:ring-[3px] focus:ring-brand/20` on text fields; `active:bg-black/5` on rows; and the tap-highlight rule in the base layer.

### 7. No needless polling, and every subscription is cleaned up

*Added 2026-10-08 as a standing rule for all apps, after the user asked how polling slows apps down.*

**Rule:** Get fresh data the cheapest way that works, in this order:
1. **Fetch on demand.** Load once when the screen opens, then refetch after the user saves something, when the tab becomes visible again, or when they pull to refresh. Most screens need nothing more.
2. **Subscribe** when the source can push changes (Supabase Realtime, browser events, webhooks). Every subscription must be removed when the component or screen that made it goes away.
3. **Poll** only when nothing can notify you (an outside API with no push, waiting on a long job). Use the longest interval you can live with (30 to 60 seconds, not 1 to 5), pause while the tab is hidden, and stop as soon as the answer arrives or the user leaves.

**Why:** Polling sends requests even when nothing has changed. It costs network, database and battery, multiplies with every component and every user, and still shows changes late. Subscriptions that are never removed pile up, so the same update fires several times and the app gets slower the longer it stays open.

**Detect:**
- Code: list every timer and refetch interval, then check each one is justified and stoppable:
  ```bash
  grep -rnE 'setInterval|refetchInterval|pollInterval|refreshInterval' src
  ```
  List every subscription and listener, and check each one has a matching cleanup in the same effect's return function:
  ```bash
  grep -rnE '\.channel\(|\.subscribe\(|onAuthStateChange|addEventListener|new (WebSocket|EventSource)' src
  grep -rnE 'removeChannel|unsubscribe|removeEventListener|\.close\(\)|clearInterval' src
  ```
  Fail: a `setInterval` under 15 seconds with no stop condition; a `useEffect` that subscribes or adds a listener with no cleanup return; a poll on data the app could subscribe to (its own Supabase tables).
- Browser: open each main screen, leave it untouched for 60 seconds, then run:
  ```js
  performance.getEntriesByType('resource').filter(r => performance.now() - r.startTime < 60000 && /fetch|xmlhttprequest/.test(r.initiatorType)).map(r => r.name)
  ```
  Requests while idle mean something is polling; each one must map to a justified poll from tier 3. Then navigate between screens five times and back. Live updates must arrive once, not five times; doubled toasts or rows mean a subscription leaked.

**Standard fix:** one shared hook per pattern, so screens don't hand-roll timers or channels.
```ts
// Tier 2: subscribe with guaranteed cleanup.
useEffect(() => {
  const ch = supabase.channel(`items-${userId}`)
    .on('postgres_changes', { event: '*', schema: 'public', table: 'items', filter: `user_id=eq.${userId}` }, onChange)
    .subscribe()
  return () => { supabase.removeChannel(ch) }
}, [userId])

// Tier 3: a polite poll. Slow, paused when hidden, stops when done.
export function usePoll(fn: () => Promise<boolean>, ms = 30000) {   // fn returns true when finished
  useEffect(() => {
    let stop = false, t: ReturnType<typeof setTimeout>
    const tick = async () => {
      if (stop) return
      if (document.visibilityState === 'visible' && await fn()) return
      t = setTimeout(tick, ms)
    }
    tick()
    return () => { stop = true; clearTimeout(t) }
  }, [fn, ms])
}
```
With TanStack Query, prefer `refetchOnWindowFocus` and `invalidateQueries` after mutations over `refetchInterval`. Where a poll is truly needed, use `refetchInterval: 30000`, leave `refetchIntervalInBackground` false, and pass a function that returns `false` once the job is done.

### 8. One version of everything: no stacked v1s, no unexplained fallbacks

*Added 2026-10-08 as a standing rule for all apps. AI tools tend to build a new version beside the old one "just in case", then later edit the wrong one.*

**Rule:** The app has exactly one working version of each thing.
- When a new version replaces an old one, the same change moves every screen over to it and deletes the old one. Git keeps the history, so nothing is kept "just in case".
- No files or components named `V2`, `New`, `Old`, `Legacy`, `Copy`, `Backup`, `Temp` or `Deprecated`, and no folders like `old/` or `backup/`.
- A fallback (try this, and if it fails do that) is only allowed for things outside the app's control that really do fail: the network, an outside service, a browser missing a feature. Each one has a one-line comment saying what it guards against. A fallback that hides our own bug is not allowed: fix the bug.
- A compatibility shim (a redirect for a renamed page, code that reads data saved in an old format) has a comment giving the reason and when it can be removed.

**Why:** Two versions of the same thing means some screens use one and some use the other, fixes land in the wrong copy and seem to do nothing, and a hidden fallback makes the app behave differently depending on which path ran. The leftovers grow with every round of changes.

**Detect:**
- Code: suspicious names and comments:
  ```bash
  find src -iregex '.*\(v[0-9]\|new\|old\|legacy\|copy\|backup\|temp\|deprecated\)[^/]*\.[jt]sx?$'
  grep -rniE 'fallback|legacy|deprecated|backwards?.?compat|for now|temporary|todo:? remove|just in case' src
  ```
  Unused files and exports (leftover old versions usually show up here):
  ```bash
  npx knip
  ```
  For each hit: is it the only version? Does it have a stated reason? Is it still used?
- Browser: for anything the code search shows in two versions, open every screen that uses it and check they all use the current one.

**Standard fix:** move every caller to the current version, delete the old one in the same change, and run the app to confirm nothing still pointed at it. Give each justified fallback or shim its one-line reason comment (and a removal condition for shims). Report anything deleted so the user knows what went.

### 9. Build once, use everywhere: one shared piece per job

*Added 2026-10-08 as a standing rule for all apps, generalising two apps' shared cards and dialogs.*

**Rule:** Anything that appears in more than one place is built once as a shared piece and reused: cards, buttons, dialogs, the delete confirmation, empty states, lists and tables, pins and map popups, photo pickers, and helpers like date and money formatting. Screens use the shared piece with options for real differences; they never copy and tweak it. Change it once and it changes everywhere. The same action uses the same word everywhere (Archive / Restore / Delete).

**Why:** Copies drift apart. A fix or a design change reaches one screen and not the others, so the app looks and behaves differently from tab to tab, and people have to relearn it on each screen.

**Detect:**
- Code: copy-pasted blocks and hand-built repeats:
  ```bash
  npx jscpd src --min-lines 15 --silent
  grep -rnE 'window\.confirm|<dialog|toLocaleDateString|Intl\.NumberFormat' src
  ls src/components | sort
  ```
  Flag: duplicated blocks across screens, more than one component doing the same job (two card components, two confirm dialogs), formatting done inline in several places, and different words for the same action.
- Browser: visit every screen that shows cards, dialogs, lists, buttons and confirmations, and compare like with like. The same kind of thing must look and behave the same everywhere.

**Standard fix:** pick the strongest existing version, make it the shared piece (`src/components` for UI, `src/lib` for helpers), add options for the real differences, move every screen onto it and delete the copies (rule 8). List the shared pieces in the repo's `CLAUDE.md` / `AGENTS.md` under "Use these first", so any AI working on the app reaches for them before building something new.

### 10. Sign-in and sign-up screens meet the standard checklist

*Added 2026-12-02 as a standing rule for all apps, after Tally's first sign-in screen shipped without a show/hide password toggle or a "Forgot password?" link.*

**Rule:** Every sign-in and sign-up screen has:
- **Show/Hide password:** a toggle next to every password field that shows what was typed, and masks it again (dots) when turned off. Masked by default.
- **Forgot password?:** a link on sign-in that leads to a reset flow that actually works. Never a dead link.
- **Password rules up front:** on sign-up, the requirements (e.g. "At least 8 characters") are shown under the field before submitting, not only as an error after.
- **Password managers work:** `autocomplete="email"` on email, `current-password` on sign-in, `new-password` on sign-up, so Keychain and password managers fill and save.
- **Plain-English errors** next to the form (wrong password, email already used), and the button shows it's busy and can't be pressed twice.
- **Enter submits**, and each label is tied to its field.
- **Easy switching** between sign in and create account on the same screen.

The password field is one shared component (rule 9), so every password box in the app gets the toggle.

**Why:** These are what people expect from any sign-in screen. Without the toggle people mistype and get locked out; without forgot password a lost password means a lost account.

**Detect:**
- Code:
  ```bash
  grep -rnE 'type="password"|type=\{?["'\'']password' src   # should appear only inside the shared password component
  grep -rniE 'forgot' src                                   # a forgot-password link and flow must exist
  grep -rnE 'autoComplete=|autocomplete=' src
  ```
- Browser: on sign-in and sign-up, type a password, press Show (it appears), press Hide (dots again); press "Forgot password?" and complete a reset; check the sign-up rules are visible before submitting.
- Test: a Playwright test that the password field is `type="password"`, becomes `type="text"` after Show, and `type="password"` after Hide, and one that walks the reset flow.

**Standard fix:** one shared `PasswordField` component (label, input, Show/Hide button with `aria-label` "Show password" / "Hide password", optional hint) used for every password box; a "Forgot password?" link on sign-in wired to the backend's reset flow (Supabase: `resetPasswordForEmail` or an email code); the Playwright tests above in `npm run check`.
