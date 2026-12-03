# Supporting data lives on a hidden calculation sheet

Tables that only feed a chart or a KPI (monthly performance, the waterfall's data, the highlight-KPI values) move to a `Calculations` sheet that's hidden at the end. The report then shows only what adds value to the viewer, while charts and linked text boxes still read live values. Each block gets an italic label saying what it feeds, so the backend stays understandable. The alternative, keeping the tables on the report, repeats what the charts already say.

## Consequences

- A chart-specific data table (e.g. costs × −1 for the waterfall) is added rather than changing the source values.
- KPIs are laid out one per row in a fixed grid (K9:K13, N9:N13), so linking the KPI cards is predictable.
