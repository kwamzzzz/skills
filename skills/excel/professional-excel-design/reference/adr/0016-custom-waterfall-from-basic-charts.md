# The waterfall is built from basic chart types

He builds the Detailed Analysis waterfall from stacked columns (first bar, last bar for assets, last bar for liabilities), two hidden lines with up/down bars for the changes, a label series and a scatter series whose error bars draw the connectors. The native waterfall (Excel 2016) can't change colour with the selected type and doesn't work in every Excel version.

## Considered Options

- Native waterfall: quick, used in the report video, but one colour scheme and no dynamic labels.

## Consequences

- Seven chart data columns on Calculations (First, Change Start, Change End, Last Assets, Last Liabilities, Label Position, Connector Position).
- Value labels come from cells ("Value From Cells"), which the rebuild writes as a c15 extension.
