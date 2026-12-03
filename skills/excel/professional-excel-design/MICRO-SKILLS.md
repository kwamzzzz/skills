# Micro skills

The small moves inside `professional-excel-design`. Each does one job. The skill picks the ones the job needs.

## Report: workbooks people read

| Move | What it does |
|---|---|
| **sheet-template** | One template sheet (padding column, 20 pt title, grey subtitle), copied for every sheet. |
| **strip-and-reinstate** | Clear all formatting, then add back only what has meaning. |
| **table-structure** | Bold header, one light line under it, wider columns. |
| **sibling-widths** | Sheets with the same shape get the same column widths. |
| **custom-table-style** | A real Excel table style in the meaning colour. No filter buttons. |
| **report-sections** | Group the content, then give each group a white outlined section. |
| **calc-sheet** | Hidden sheet for chart data and KPIs, each block labelled. |
| **chart-declutter** | No title, border, gridlines or value axis. Small data labels. |
| **inputs-vs-outcome-combo** | Columns for the parts, a line for the result. |
| **table-chart-fusion** | A table with a bar chart lined up row by row. Replaces pie charts. |
| **waterfall-from-kpis** | Start, parts, result: a native waterfall. |
| **kpi-cards** | Text boxes linked to cells: title, big value, grey context line. |
| **meaning-palette** | One colour per kind of information, everywhere. |
| **attention-hierarchy** | Grey background, white sections, KPIs biggest. |

## Tool: workbooks people come back to

| Move | What it does |
|---|---|
| **settings-sheet** | Every set-once value and on/off choice, named and described. |
| **active-categories-table** | Category lists as tables that grow, with hidden spare rows. |
| **named-positions** | Names for each section's header, first, last and total row. |
| **row-relative-names** | A name per helper column, so formulas read like sentences. |
| **flags-and-sentinels** | Conditions as 1/0 columns that multiply, not nested IFs. |
| **dated-period-headers** | Month headers are real dates shown as `mmm`. |
| **zero-based-check** | "To be allocated" row with ✓ when every pound has a job. |
| **tracking-table** | A record table with dropdowns that follow each other and red flags for bad entries. |
| **sort-proof-balance** | A running balance that survives any sort or filter. |
| **effective-date-shift** | Late income counts towards next month, shown with an arrow. |
| **selectors-and-interpreters** | Year and period dropdowns, turned into numbers by named cells. |
| **dynamic-breakdown** | A table that sorts itself within each section. |
| **doughnut-with-live-legend** | Top five plus Other, shaded dark to light, legend in cells. |
| **focus-vs-faded-columns** | The chosen period in colour, every other period grey. |
| **kpi-tiles** | Rounded white tiles with linked text and pills. |

## Tracker: balances that change over time

| Move | What it does |
|---|---|
| **levels-and-flows** | Month-end values on one sheet, money moves on another. The difference is growth. |
| **signed-flow-records** | One sign rule: + into the account, − out of it. Even for loans. |
| **base-month-column** | The month before tracking starts holds the opening balances. |
| **month-flags** | Hidden 1/0 rows say which months are empty, complete or latest. |
| **lazy-or-strict-latest** | "Latest month" means any data, or no gaps. The user picks. |
| **time-span-selectors** | From / To pickers whose lists follow each other. |
| **named-slice-series** | Chart series that grow and shrink with the time span. |
| **events-on-chart** | A comment row that labels events on the line. |
| **goal-lines** | Goal table with progress bars, goals drawn as dotted lines. |
| **custom-waterfall** | A waterfall built from basic charts, so its colours can change. |
| **sortable-breakdown** | Start, put in, growth per account, sorted by any column. |

## Building: how Claude gets it right

| Move | What it does |
|---|---|
| **verify-in-excel** | Build, open in desktop Excel, screenshot, compare. |
| **background-snapshot** | Screenshot Excel without bringing it to the front. |
| **border-weight-lint** | Fail the build if lines are too heavy for a Mac. |
| **excel-xml-patches** | Write what openpyxl can't: table styles, waterfalls, linked text boxes. |
| **xlfn-prefix** | Newer functions need `_xlfn.` in the file, or Excel shows `#NAME?`. |
| **chart-series-cache** | Give chart series cached values, or Excel ignores hidden legend entries. |
| **labels-from-cells** | "Value From Cells" data labels. |
| **shapes-into-drawing** | Tiles and linked text injected into the sheet drawing. |
| **quiet-excel-testing** | Alerts off when testing files that may break. Never close other workbooks. |
| **bisect-refused-file** | Drop one feature at a time until Excel opens the file. |
| **probe-excel-xml** | Make the change in Excel, save a copy, read the XML it writes. |
