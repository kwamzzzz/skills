# Logic as 1/0 flags that multiply

Conditions are turned into numbers (`OR(...)*1`, `1*Switch`, `--(...)`) and kept in their own helper columns. A result is then a product: `Flag × Flag × Value`, so a 0 anywhere switches it off. He uses this for row types (exactly one of Is_Header, Is_Cat, Is_Total and Is_Empty is 1), for SUM over arrays with conditions, and for the chart switches.

## Considered Options

- Deep nested IFs in one cell: he does use them, but only where every case needs its own branch (days passed in period).
- FILTER or SUMIFS: SUMIFS can't test YEAR() or MONTH() of a column, and FILTER would need Excel 365.

## Consequences

- A checksum column (the flags must add up to 1) proves the row logic.
- SUM over arrays has to be entered as an array formula when the file is written outside Excel 365.
