# Name every position and helper column

In the budget tool he names the row positions of each section (`Income_Header_Row`, `_Min_Row`, `_Max_Row`, `_Total_Row`) and gives every hidden helper column a sheet-scoped, row-relative name (`Is_Cat`, `Tracked`, `CC_In_Focus`). Formulas then read like sentences (`CC_In_Focus*CC_Show_Type*MIN(CC_Tracked,CC_Budget)`) and keep working when the tables grow or move. Prefixes group the names by where they live: `Out_` for the visible breakdown and `CC_` for chart calculations.

## Considered Options

- Plain cell references: shorter to type, but every formula has to be decoded, and inserting a row silently breaks positions.
- LET / dynamic arrays: he avoids them so the tool works in older Excel versions too.

## Consequences

- Plan all the helper columns and their names before writing a formula.
- In the file, a row-relative name is stored relative to A1 (`'Budget Dashboard'!$C1`). A bare table name inside a name must be written `Table[]`, or Excel refuses to open the file.
