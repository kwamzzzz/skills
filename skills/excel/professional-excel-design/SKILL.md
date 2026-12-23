---
name: professional-excel-design
description: "Make an Excel workbook look professional the way The Office Lab does, sized to the job: a light tidy, a designed report, or a reusable tool (six rules — structure, noise, sections, clarity, colour, contrast). Use when making an Excel report, dashboard or KPI workbook, a budget, tracker or planner people reuse, cleaning up a messy spreadsheet, or when the user asks for \"professional\", \"clean\" or \"Office Lab\" Excel design. Not for the \"retro\" look (that's retro-excel-style)."
---

# Professional Excel design (The Office Lab workflow)

A human designer's process, distilled from "Learn Professional Excel Design in 40 Minutes". Apply the six rules **in order, each across the whole workbook** before starting the next. The vocabulary (section, highlight KPIs, meaning colour…) is defined in [`reference/GLOSSARY.md`](reference/GLOSSARY.md); the why behind each move is in [`reference/adr/`](reference/adr/).

## First, size the job

Be **proportionate**. Professional means fit for purpose, not every technique. Before touching anything, read the context: what the workbook is for, who opens it, how often, how big it is, and what the user actually asked. Then pick the lightest level that does the job:

| Level | When | Moves |
|---|---|---|
| **Tidy** | An existing sheet that just needs to look right, or a quick ask | Rules 2, 3, 5 and 6 on the cells that are there: strip noise, consistent number formats, clear headers, one meaning colour, room to breathe. No new sheets, no charts the user didn't have. |
| **Report** | A summary people read (monthly report, results, a one-off analysis) | Tidy, plus rule 1 (separate input / report / calculations), sections, a highlight KPI band, decluttered charts. |
| **Tool** | Something reused over time, where people enter data and pick periods or views (a budget, a tracker, a dashboard) | Report, plus the Tool moves in [`tool.md`](tool.md) that answer a need: a Settings sheet, tables that grow, named positions and helper columns, 1/0 flags, selectors, dynamic breakdowns, KPI tiles, a development date. Read `tool.md` before building at this level. |

Go up a level only for a need you can name ("the user enters a new month every month", "three people read this on a call"). Keep an existing file's own structure unless it is the problem. If the level is genuinely unclear, ask one question.

Done when: every move you made answers a need you can name, and for every rule you skipped you can say why it wasn't needed.

## The six rules

These are the lens for every level. At **Tidy** apply them to what's already there; the build-from-scratch details below matter at **Report** and **Tool**.

**1. Clear worksheet structure.** Inputs, report and calculations live on separate sheets. Build a `_template` sheet first, then duplicate it for every sheet.
- Template: column A narrow (≈2) as padding · B2 title, bold 20 pt · B3 subtitle, 9 pt grey (`7F7F7F`) carrying context like `H1 2026 (Jan-Jun) | All amounts in USD` · zoom 85% · Calibri 11.
- Done when: every sheet comes from the template and no sheet mixes raw data with the report.

**2. Remove visual noise.** Gridlines off everywhere. Clear all formatting, then reinstate only the minimum (*strip and reinstate*). Drop total rows from input tables so they can grow.
- Numbers: inputs keep cents (Accounting `0.00`). On the report, money and counts get no decimals and percentages one decimal. Dates `dd-mmm-yy`.
- Done when: every cell's formatting can be justified by meaning.

**3. Clear visual content structure.**
- Tables: bold header with a thin bottom border (lines things sit on are light: 1 px black on Windows, `7F7F7F` thin when viewed on a Mac), columns wider than autofit, short status columns centred, identical widths on *sibling sheets*.
- Report: first group the content (which pieces belong together?), then give each group a *section*: a white block outlined in a very light thin border (`D9D9D9` on Windows, `E6E6E6` when viewed on a Mac), padding columns at its edges, a bold title, and a narrow separator column between side-by-side sections. Put the *highlight KPIs* band across the top.
- Done when: every piece of report content sits in exactly one section with related content.

**4. Show information clearly.** For each element ask: keep, move or delete? Then make what stays the easiest thing to read.
- Supporting tables go to a hidden *calculation sheet*, each under an italic label with a bottom border saying what it feeds. Make a small *chart data table* instead of bending source values.
- Charts are *decluttered*: no title, fill, border or gridlines. Delete the value axis and use 8 pt data labels in `$#,##0.0,"K"`. Legend top left.
- Time series: *inputs vs outcome* combo (columns for the parts, a line with small circle markers for the result; overlap −10%, gap 75%).
- Breakdowns: a table (dashed light-grey row lines, bold total row with a top border) *fused* with an axis-less bar chart, one bar per row, category order reversed, gap 50%. **Pie charts are replaced by this every time.**
- A result built from parts: a waterfall with the result set as the total, thin light-grey connector lines between bars and a light-grey baseline (keep both, since they show the flow).
- Highlight KPIs: *KPI cards*, each three text boxes linked to calculation cells (title, value, a self-explaining secondary line built with `&" transactions"` / `TEXT()`), with separators, all grouped.
- Done when: nothing on the report repeats something else on the report.

**5. Use colour intentionally.** One *meaning colour* per kind of information, everywhere it appears (table header, bars, labels). Related things share a hue; the result gets its own.
- Pick one named palette per workbook: **Navy report** (revenue `8E94B7`, costs `D3D4E4` with table header `E7E9EF` and black text, net profit `172244`, stripes `F9F9F9`) or **Budget tool** (see `tool.md`). Labels are one shade darker than their bar. Shades come from Excel theme tints (darker 25%, lighter 40/60/80%), not invented hexes.
- Custom table styles carry the colours onto the input sheets.
- Done when: every colour on every sheet can be named by what it means.

**6. Guide attention with contrast.**
- `F9F9F9` fill on the whole sheet except the sections (his Ctrl+A, then deselect the sections), so the white sections pop. Gridlines off alone isn't enough, because then the sections and the background are both white.
- KPI values bold 18 pt · KPI titles slightly smaller, pure black · secondary KPIs smaller, dark grey (`595959`) · section titles bold 14 pt · section content 1 pt smaller (10 pt).
- Finally hide `_template` and `Calculations`, and open on the report.
- Done when: the eye lands on highlight KPIs, then section titles, then content.

## Building it (Claude's mechanics)

Read [`building.md`](building.md) before writing any code. It covers what openpyxl can't do and the proven XML workarounds: custom table styles, filter buttons, the waterfall, linked text-box groups, label formats, cell-anchored charts. It also covers how to verify in desktop Excel. 
Every step needing Excel's UI gets an automated workaround, never a manual step for the user. On a Mac, every copied line goes **one step lighter** and no line is medium (see building.md); `scripts/border_lint.py` enforces it. The work is done when the file opens in desktop Excel **without "Repaired"**, the screenshot matches the intended design, and every formula evaluates.
