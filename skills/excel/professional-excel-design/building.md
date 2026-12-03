# Building it with openpyxl plus XML patches

Everything below was proven by building real workbooks with openpyxl and opening them in desktop Excel.

## Build → open → look loop

1. Build the workbook with openpyxl, then run the post-processing patches on the saved file.
2. Close the previous copy in Excel (only that workbook: `close workbook "<name>.xlsx" saving no`, never "every workbook"), then run `scripts/excel_snap_bg.sh <xlsx> <sheet> <out.png>`: it opens the file with `open -g` and captures Excel's window by id **without bringing Excel to the front**, so the user's typing never lands in the workbook. (`scripts/excel_snap.sh` activates Excel; use it only when he isn't working.) It opens the file the way Finder does (no Grant Access prompt), shows the sheet and screenshots the workbook's own window.
3. Check that the window title has no **"Repaired"**, the values are right (Excel calculates on open) and the layout matches the target. Fix, rebuild, repeat.
4. When testing XML that may break: `tell application "Microsoft Excel" to set display alerts to false` first. A broken file then simply fails to open, instead of putting a repair dialog on the user's screen. Set it back to `true` afterwards.

## What openpyxl can't do, and the fix

| Need | Fix |
|---|---|
| Custom table style (header fill, stripes) | Append `TableStyle` to `wb._table_styles`, with `DifferentialStyle`s added via `wb._differential_styles.add()`. Use the **returned index**: the list de-duplicates, so `len()-1` points at the wrong style. |
| No filter buttons on a table | openpyxl always writes `<autoFilter>`. Strip it from `xl/tables/*.xml` after saving. |
| Data-label number format (`$#,##0.0,"K"`) | openpyxl omits `sourceLinked="0"`, so Excel ignores the format. Patch the attribute into every `<numFmt>` in the chart XML. |
| Label fill with transparency and soft edges | Insert `<spPr>` (white, `alpha 80000`, `softEdge`) before the series' `<txPr>` in `<dLbls>`. |
| Waterfall chart | Hand-written `xl/charts/chartEx1.xml` (`layoutId="waterfall"`, `subtotals idx`, `connectorLines="1"` styled by the series `<a:ln>` in `BFBFBF`, with each `dataPt` given `<a:ln><a:noFill/>`), plus a drawing anchor in `mc:AlternateContent` (`Requires="cx1"`, 2015/9/8 namespace), plus content types. **It must have `style1.xml` and `colors1.xml` attached through `chartEx1.xml.rels`, or Excel deletes the whole drawing.** |
| KPI cards (text boxes linked to cells) | `<xdr:sp textlink="Calculations!$K$9">` with a `<a:fld type="TxLink">` run. Put the rectangle, text boxes and separator lines in **one `grpSp` inside a `twoCellAnchor`** on the band's cells. |
| Charts lined up with cells | Use a `TwoCellAnchor` to cells, never pixel sizes: Mac and Windows Excel draw columns at different pixel widths. For a fused bar chart, make it ~7.5 rows tall, centred on the 6 table rows (Excel keeps bars in ~80% of the height). |
| Line weight on a Mac (any copied design) | Tutorials filmed on a high-DPI screen draw a thin border 1 device pixel wide; Excel for Mac draws it 2, so sampled colours look twice as heavy. Go one step lighter: grids `BFBFBF` → `D9D9D9`, black lines → `808080`, coloured box lines lightened, **medium lines → thin**. Run `scripts/border_lint.py` after every build (`if border_lint.lint(out): sys.exit(...)`): it fails on medium/thick non-white lines and grey darker than `808080`. |
| Light lines that look right on a Mac (header underlines, total lines, dashed row lines) | Use thin `7F7F7F` for the lines things sit on and dashed `D9D9D9` for row separators. The "hair" style shows as dotted on a Mac, so don't use it. |
| Light borders that look right on a Mac | Mac Retina draws Excel's thin border ~25% heavier relative to rows than Windows does. For hairline-light outlines use `E6E6E6` for cell borders and 0.5 pt (`w="6350"`) for shape lines. |
| Background outside the sections | Give every column a style fill of `F9F9F9` (`column_dimensions[..].fill`, plus one `ColumnDimension` covering columns 31–16384), so the whole sheet is grey. Then give the section cells a white fill with their outline borders. |

## Tool level (budget video): what openpyxl can't do, and the fix

| Need | Fix |
|---|---|
| Name referring to a whole table (`MIN(ROW(Income))`) | Write `Income[]` in the file. Excel shows `Income`, but a bare table name inside a defined name makes **Excel refuse to open the file** without saying why. |
| Row-relative helper-column names | `ws.defined_names["Is_Cat"] = DefinedName("Is_Cat", attr_text="'Sheet'!$F1")`: sheet scope, stored relative to A1. |
| SUM over arrays with conditions | `ArrayFormula("K13", "=SUM(T[Amount]*(T[Type]=Type)*...)")`, or SUMPRODUCT. |
| Chart with dates as categories that must stay a Text axis | Set `x_axis.auto = False` **and** write the category `numCache` Excel writes (`ptCount` = every slot, a date only where there is one) plus `noMultiLvlLbl`, `lblAlgn` and `crosses`. Without the cache Excel folds the axis into date slots. |
| Manual plot area (full-bleed doughnut, progress bar) | Set `chart.layout`, not `chart.plot_area.layout`: openpyxl overwrites the plot area's layout with the chart's when it writes. |
| No chart title on a single-series chart | Add `autoTitleDeleted val="1"` before `plotArea`, matching prefixed and unprefixed XML. |
| KPI tiles, pills, linked text | Inject `xdr:sp` into the sheet's drawing: `roundRect` (`adj` 6000 for tiles, 50000 for pills), `outerShdw`, text boxes with `textlink` and a `TxLink` field. Put backgrounds **before** the charts in the XML and text after (z-order). Anchor `twoCellAnchor editAs="absolute"`. A sheet without a drawing needs the part, a relationship, a content type and `xmlns:r` on the sheet root. XML-escape shape names ("Year & Period"). |
| Doughnut point colours | openpyxl `DataPoint(idx, spPr=GraphicalProperties(solidFill=..., ln=white 9525))`. |
| Clickable switches on a Mac | Form-control checkboxes (VML + `ctrlProps` + `<controls>`) work, but Excel for Mac draws them heavy (3-D or flat). Prefer a **switch cell**: one Calibri cell, "🗹 Label" / "☐ Label" from a list validation. Use 🗹 U+1F5F9, because ☑ and ✅ draw as emoji on a Mac. The switch reads `=NOT(ISNUMBER(FIND("☐",cell)))`, because `LEFT(…,1)` would split the two-unit 🗹. Frame the switches with an **unfilled** rectangle shape at the panel's own size (`Drawing.panel(box, filled=False)`): cell borders follow the column edges and come out too big, and an unfilled shape catches clicks only on its outline. |
| Validate in Excel | Open with `open -a "Microsoft Excel" <file>` (AppleScript `open` raises a Grant Access prompt). If Excel refuses a file, keep alerts off and bisect by building variants that each drop one feature. To learn the XML Excel wants, make the change in Excel, save a probe copy with an HFS path into the project folder, read it, and delete it. |

## Tracker level (net worth video): what openpyxl can't do, and the fix

| Need | Fix |
|---|---|
| `IFNA` and other newer functions | Excel shows `#NAME?` unless the file says `_xlfn.IFNA`. Add the prefix after saving, in the sheets **and** in `workbook.xml` (defined names). |
| `INDEX(list, MATCH(array, …))` returning a whole array (a named formula per record) | Excel evaluates openpyxl's formulas the legacy way, where INDEX returns only the first match. Wrap the row numbers: `INDEX(list, N(IF(1, MATCH(…))))`. |
| Chart series from defined names | Build `Series(NumRef(f="Calculations!name"))` by hand. openpyxl renumbers series `idx` per chart (line series first, then area); legend entries use those numbers. |
| Hide legend entries | `LegendEntry(idx, delete=True)` is dropped by Excel unless every series ref has a `numCache` with the right `ptCount`: patch one in. Set `legend.overlay = False`. |
| Data labels "Value From Cells" | c15 extension: `c15:datalabelsRange` (with `c15:f`) in the series `extLst`, plus `c15:showDataLabelsRange val="1"` in its `dLbls`. Chart XML is unprefixed, so match both forms. |
| Transparent series fill | openpyxl writes no `<a:alpha>`: give the series a sentinel colour (`010101`) and swap it for colour + alpha after saving. |
| Scatter series in a combo | Use `XYSeries`, not `Series`. Horizontal connectors are x error bars (`errDir x`, `errBarType plus`, fixed value 1). |

## Namespaces

openpyxl writes chart and drawing XML with a **default namespace** (`<wsDr xmlns=…>`, `<lineChart>`, no `c:`/`xdr:` prefix). Patches match unprefixed tags, and anything injected with `xdr:`/`a:` prefixes needs those prefixes declared on the root element.

## Formulas

- When copying a tutorial, take its formulas from the practice file and shift references the way Excel does when a table is cut to another sheet. Mark any formula you inferred with a cell comment.
- Array formulas: `ArrayFormula("K13", "=SUM(...)")`. Post-2007 functions need the `_xlfn.` prefix (`_xlfn.DAYS`).
- Excel tables keep structured references (`SUM(RevenueTable[Revenue])`). Keep the table names identical to the source.
