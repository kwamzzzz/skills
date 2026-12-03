# Tool level: workbooks people come back to

Read this only when the job is a **Tool**: a workbook people return to, enter records into, and steer with dropdowns or switches (a budget, a tracker, a planning workbook, an interactive dashboard). Distilled from The Office Lab's "Ultimate Personal Budget" and "Ultimate Net Worth Tracker" (videos: https://www.youtube.com/watch?v=eKyAOjH3Crk and https://www.youtube.com/watch?v=Xv0u5fACEEo; the why is in `reference/adr/` 0009–0016).

Stay proportionate inside the Tool level too. Pick the moves below that answer a need you can name ("the user adds categories over time", "they want to view any month"), and skip the rest.

Start, as he does, from the user's **routine**: what they do once (set up, plan), each time something happens (enter a record), and each time they look (review a running period, a finished one, the year). Write it down in one line per step, then pick the moves that serve each step.

## The moves, by need

| Need | Move |
|---|---|
| A value the user sets once (start year, a threshold) or a choice about how the tool behaves | **Settings sheet**: navy section bars and a mid-light gray outline. Each setting gets a workbook name (`Starting_Year`), a light input fill, a 9 pt italic dark-gray description of what, how and when to change it, and validation with a plain error message. A dependent setting turns gray when its feature is off (conditional format). |
| Lists that grow (categories) | One-column **Excel table per list**, named after its type, with no filter buttons. Hidden **reserve rows** below it become categories when the table grows. **Named positions** `X_Header_Row`, `X_Min_Row` (`MIN(ROW(X[]))`), `X_Max_Row`, `X_Total_Row`. Totals over table rows only: `SUM(INDIRECT(ADDRESS(X_Min_Row,COLUMN())&":"&ADDRESS(X_Max_Row,COLUMN())))`. Inactive rows gray, active rows tinted by conditional format. |
| Periods across columns | Headers are **real dates** (`=DATE(E$5,1,1)`) shown as `mmm`: display and lookup key in one. Lock the row only. Extend year blocks by autofill so conditional-format ranges grow instead of multiplying. Group the months and freeze the labels. |
| The user enters records | A **tracking table**: dropdowns whose values equal the table names, so the next column can be `=INDIRECT(type cell)` (a dependent list); a custom error for every rule; a red conditional format for old entries that are no longer valid (`ISNA(MATCH(...))`). Amounts are entered positive and signed by formula. Calculated columns get a light-gray header and gray text. A running balance uses `SUMPRODUCT(..., --(Date<=[@Date]), ...)` so it survives sorting. |
| The user picks a year or period | **Selectors** at the top right: a header, a light input fill, and an italic gray instruction with an arrow ("Select the period to view →"). List values live on a hidden Dropdown Data sheet and include "Current Year" and "Current Month". Months are stored as dates shown `mmmm`. Named **interpreters** (`Selected_Year`, `Selected_Period`, `Selected_Period_Display`) turn the choice into numbers. |
| A dynamic table (rows depend on data) | Hidden **pre-calculation columns**, each with a sheet-scoped **row-relative name** (stored relative to A1: `'Sheet'!$C1`). A walking Row ID with **sentinels** (−1 = no more rows, "/1" = section gap). **1/0 flags** (Is_Header, Is_Cat, Is_Total, Is_Empty; exactly one is 1). Visible columns get `Out_` names. Style headers and totals with conditional formatting, not static formats, using Stop If True. |
| Sort within sections | Rank inside the section's own range (`RANK(x,INDIRECT(range))`), combine ranks as **`Rank1*100+Rank2`** (his text join `NUMBERVALUE(r1&r2)` breaks at 10+ items), normalise, make unique with a running `COUNTIF`, then sorted ID = header row + rank, read with `INDEX/MATCH`. |
| Show a share of a total | **Doughnut** (only for a real share-of-total with few parts): top five plus "Other" from a small chart data table; points shaded dark to light (theme tints −25%, 0, +40%, +60%, +80%) and Other in light gray; hole ~78%; no title or legend. A cell **legend** beside it, with conditional-fill swatches (`=label<>""`) so a swatch shows only when it has an amount. Otherwise prefer the fused bar chart. |
| Compare actual with plan over time (any chart by period, when a plan or target exists per period) | Every over-time chart shows the **plan next to the actuals**; a chart of actuals alone hides the comparison the tool exists for. His move, **focus-vs-faded stacked columns**: per period, one bar per type plus an empty row as the gap. Six series: In Budget, Remaining and Excess for periods in focus (main colour, light tint, darker shade) and for periods not in focus (grays). The category axis is a **Text axis**. Optional TRUE/FALSE **switches** (`1*Switch`) show or hide parts, each driven by a switch cell ("🗹 Income" / "☐ Income" picked from a list) in a small framed panel. |
| Compare actual with plan **while the period is still running** | Show how far through the period you are next to the comparison, or every plan line reads "under" mid-period and misleads. His move: a **Period Compl.** tile, days passed ÷ days in period (progress bar), from `Current_Date`, so 20% of the year gone is read against each line's % used. A "year to date" option, which compares against the plan only up to the current month, answers the same need. |
| Track balances that change by themselves (investments, debts, property) as well as by the user's money | **Levels and flows**: month-end values per position on one sheet, every money movement as a signed record on another. Value − (start value + contributions) = **gain** (assets) or **cost** (liabilities). One sign rule for every record: + = money into the position, − = out of it, for assets and liabilities alike (a loan repayment is +), explained by a 2 × 2 guidance box above the table. A **base month** column (the month before tracking starts) holds each position's opening balance. |
| Know which months hold usable data | Hidden **month flags** above the month headers, one 1/0 row each: start, base, ignore (before the base), empty, completed (every position filled), latest tracked. Column-relative names (`'Sheet'!A$7`) let conditional formats read their own column: navy header once a month has data, "mmm ✓" when complete. Offer **Lazy** (last month with any data) or **Strict** (last month with no gaps before it) in Settings when gaps are likely. |
| The user picks a time span | **From / To selectors**: From = "First Tracked", "Focus - 1Y/2Y/3Y" or a month; To = "Latest Tracked" or a month. Lists on Dropdown Data depend on each other (From stops at To). Every chart series is a **named slice** `INDEX(row,MATCH(start)):INDEX(row,MATCH(focus))`, so charts follow the span with no helper copies. |
| Mark events or goals on a time chart | A comment row under the months feeds "Value From Cells" labels on the line (rotated vertical, white fill). Goals are a small table (name, amount, Show, target date) with a completion data bar; each goal is a dotted series `amount*IF(show<>"",1,NA())`, labelled once with its name. |
| Break a value into start / added / gained, sortable | A breakdown per category or position with Value, %, Start, Contributions, Gain/Cost; a rank per column, a **Sort by** selector, "Other" past the last row, and the sorted column's header blue with "▾" (conditional format). Beside it a **custom waterfall** (stacked first/last bars, hidden lines with up/down bars, a label series, error-bar connectors) when colours must follow a selection; otherwise the native waterfall. |
| Headline numbers on a tool | **KPI tiles**: white rounded rectangle (0.5 pt `D9D9D9` line, soft shadow: blur 65 pt, distance 10 pt, 90°, 85% transparent); title 11 bold, value 12 bold, secondary 10.5, all navy; text linked to Calculations cells that are formatted exactly as shown. Show a selection as **pills** (max-round rectangles, navy line). A progress bar is a one-bar chart (0–1, gap 0, `D9D9D9`) behind the value. Put tile 1 in the same place on every sheet. |
| Anything time-based | Use a **development date**: the name `Current_Date`, fixed while building and set to `=TODAY()` last. Never call `TODAY()` in formulas. |

## Build order (his)

Settings → the plan sheet (one type built fully as a blueprint, then copied) → summary checks → the tracking table → Calculations and tiles → Dropdown Data and selectors → dashboard pre-calculations → visible breakdown → charts (blueprint, then copies) → KPI tiles → `Current_Date = TODAY()` → hide the supporting sheets. Build each output on Calculations with dummy data first, test it by flipping the selectors, then style it.

## Done when

- For a tracker: change the time span (each From option, a past focus month) and the type/level/sort selectors, and check the results against a hand count from the records.

- Every Tool move in the workbook answers a need you can name. Moves with no need were left out.
- Where actuals are compared with a plan, a reader mid-period can tell "behind plan" from "period not over yet".
- Every chart by period shows the plan as well as the actuals wherever a plan exists.
- With `Current_Date` fixed, flipping every selector (each year, Total Year, a past, current and future month) gives the right numbers. Check them against a hand count, as he does.
- Every input has a description and a validation message, and the supporting sheets are hidden.
- `Current_Date` is `=TODAY()`, and the file opens in desktop Excel without "Repaired".

## Palettes (named options)

A palette is chosen per workbook. Each is one colour per kind of information.

| Name | Use for | Colours |
|---|---|---|
| **Navy report** | Financial reports (first video) | revenue `8E94B7`, costs `D3D4E4`, net profit `172244`, stripes `F9F9F9` |
| **Budget tool** | Income/expense/savings tools (budget video) | navy `162045` for bars and titles; income green `40D492` (headers use darker 25%, `26A96F`); expenses pink `FE1684`; savings blue `3285F3`; row fills the type colour lighter 80%; inputs navy lighter 90% (`DFE4F5`); borders mid-light gray `A6A6A6`; supporting-sheet title bar `F2F2F2` |

The budget tool's sheets put the title in a full-width 41 pt navy bar (white bold 18 pt) on main sheets, and in an `F2F2F2` bar with navy text on hidden supporting sheets. Zoom 90%, gridlines off.

## Mechanics

See `building.md` (the Tool-level rows) for the openpyxl and XML workarounds.
