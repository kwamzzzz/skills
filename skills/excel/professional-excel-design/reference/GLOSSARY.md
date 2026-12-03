# The Office Lab: Excel Design

The vocabulary The Office Lab uses for designing clean, professional Excel workbooks, as used by this skill.

## Workbook structure

**Input table**:
A sheet holding raw records (e.g. revenue or cost transactions) that the report calculates from. It is never decorated beyond readability.
_Avoid_: data sheet, source tab

**Report**:
The output sheet a viewer reads. It shows only conclusions and holds no raw data.
_Avoid_: dashboard, summary sheet

**Template sheet**:
A hidden blank sheet holding the shared layout (padding, title, subtitle, zoom) that every new sheet is duplicated from.
_Avoid_: master sheet, base tab

**Calculation sheet**:
A hidden sheet holding the supporting tables and KPI formulas that feed the report and its charts.
_Avoid_: helper sheet, backend

**Sibling sheets**:
Two sheets with the same structure (Revenue and Costs) that share column widths so that switching between them feels seamless.

## Sheet layout

**Padding**:
Empty narrow columns or rows used as margins, so content has space around it "like in a book".
_Avoid_: spacer, gap column

**Worksheet title**:
The sheet's name shown large and bold in B2.

**Subtitle**:
One short grey line under the title giving context (period, units).
_Avoid_: caption, note

**Room to breathe**:
Extra space (column width, padding, a smaller font) that reduces visual weight and makes content easier to read.

## Report structure

**Section**:
A rectangular block of cells on the report with a thin light-grey outline, a white background, padding columns and a bold title, holding one group of related information.
_Avoid_: panel, card, box

**Highlight KPIs**:
The band across the top of the report showing the few numbers a viewer must see first, without looking any deeper.
_Avoid_: header KPIs, top bar

**Primary KPI**:
A headline number in the highlight band (e.g. Total Revenue).

**Secondary KPI**:
A short, self-explaining line under a primary KPI that gives it context (e.g. "18 transactions").
_Avoid_: sub-KPI, footnote

**KPI card**:
One primary KPI with its title and secondary KPI: three linked text boxes, grouped. In the budget video he calls them tiles: a white rounded rectangle with a soft shadow.
_Avoid_: widget

**Insight group**:
A small titled list of label–value pairs in the Insights section (e.g. Profit Insights).

**Chart data table**:
A small table on the calculation sheet shaped for one chart (short labels, signs flipped), so the source values stay untouched.

## Tools (budget video)

**Tool**:
A workbook people come back to and steer: they enter records, pick a year or period, and switch features on or off. It is the heaviest of the three levels (tidy, report, tool).
_Avoid_: app, template (he sells "templates", but the thing built is a tool)

**Settings sheet**:
The sheet holding every value the user sets once and every on/off choice about how the tool behaves, each with a name and a short description.
_Avoid_: config, options tab

**Named position**:
A name that returns a row number, such as `Income_Header_Row`, `Income_Min_Row`, `Income_Max_Row` or `Income_Total_Row`, so formulas can find a section wherever it moves.

**Row-relative name**:
A sheet-scoped name for a whole helper column that always means "this row's value" (`Is_Cat`, `CC_Tracked`). Formulas then read like sentences.

**Flag**:
A helper column holding 1 or 0 for one condition (Is_Header, Is_Cat, Is_Total, Is_Empty). Flags are multiplied together, never nested, and exactly one row-type flag is 1 per row.
_Avoid_: binary column, boolean helper

**Sentinel**:
A deliberate marker value in a helper column: −1 for "no more rows", "/1" and "/2" for the gap between sections.

**Reserve rows**:
Placeholder category rows below a table. They're ignored and hidden until the table grows over them.

**Interpreter**:
A calculation that turns a dropdown choice ("Current Year", a month) into the number the formulas need (`Selected_Year`, `Selected_Period`).

**Switch**:
A TRUE/FALSE cell that turns part of a chart or a feature on or off, used in formulas as `1*Switch`.
_Avoid_: toggle, flag (a flag is a per-row helper)

**Development date**:
The `Current_Date` name, fixed to a date while building so results repeat, and set to `=TODAY()` as the last step. Formulas never call `TODAY()` directly.

**In focus / faded**:
His contrast rule for time charts: the selected period shows in its meaning colours and every other period fades to grays.

**Blueprint**:
A section, chart or tile built completely once, then copied and adapted for the others.

## Tracking levels and flows (net worth video)

**Position**:
One account or asset the user tracks (Savings Account, ETF Portfolio, Car, Mortgage), each under a category. Small items are grouped into one position; big ones stand alone.
_Avoid_: account (too narrow: a car is a position too), line item

**Base value**:
A position's balance just before tracking starts, entered in the base month (December of the year before). Every comparison and the contribution line start from it.
_Avoid_: opening balance (he never uses the term)

**Contribution**:
A money movement into or out of a position, entered as a record with a signed amount: positive = money flows into the position, negative = out of it, for assets and liabilities alike.
_Avoid_: transaction, cash flow, deposit (a repayment of debt is a contribution too)

**Gain / Cost**:
What is left of a change in value once start value and contributions are taken out: value − (start + contributions). Gain for assets (market moves, interest), cost for liabilities (interest on debt).
_Avoid_: return, profit

**Month flags**:
The hidden 1/0 rows above the month headers (start, base, ignore, empty, completed, latest tracked) that describe each month column.

**Latest tracked month**:
The newest month the dashboard can show. Lazy: the last month with any data. Strict: the last month whose earlier months all have data.
_Avoid_: current month, last month

**Time span**:
The dashboard's From (start) and To (focus) months. The focus month is the one the tiles, allocation and detailed analysis describe; the charts run from start to focus.

**Named slice**:
A name returning part of a row from the start month to the focus month, `INDEX(row,MATCH(start)):INDEX(row,MATCH(focus))`, used as a chart series so the chart follows the time span.
_Avoid_: dynamic range (too vague)

**Net leverage ratio**:
(Liabilities − cash) / (assets − cash), the Advanced mode; the Simple mode is liabilities / assets. Cash is the sum of up to three asset categories marked liquid in Settings.

## Formatting

**Visual noise**:
Any formatting that adds no meaning: gridlines, heavy fills, needless decimals, borders everywhere.
_Avoid_: clutter

**Strip and reinstate**:
Clearing all formatting from a range, then adding back only the minimum needed (alignment, number format, widths).

**Custom table style**:
A saved Excel table design that applies the header fill and row stripes, so a table keeps its look as it grows.

## Charts

**Declutter**:
Removing everything a chart doesn't need (title, fill, border, gridlines, often the value axis), because the section supplies the frame and the title.

**Fused bar chart**:
A bar chart with no axes, sized so each bar sits on its table row, making the chart part of the table.
_Avoid_: in-cell chart, sparkline (a different Excel feature)

**Inputs vs outcome**:
His combo-chart pattern: the quantities that combine (revenue, costs) as columns, and the result (profit) as a line.

## Attention

**Visual hierarchy**:
The order in which the eye should read the report: highlight KPIs, then section titles, then content.

**Contrast**:
A difference in size, weight, colour or background used on purpose to pull attention (e.g. a grey background so white sections pop).

## Colour

**Meaning colour**:
A colour that always stands for one type of information across the whole workbook (e.g. steel blue = revenue).
_Avoid_: accent colour, brand colour
