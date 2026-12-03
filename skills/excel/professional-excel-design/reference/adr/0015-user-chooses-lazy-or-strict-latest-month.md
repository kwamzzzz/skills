# The user chooses how strict "latest tracked" is

The dashboard's latest month comes from a Settings choice. Lazy: the last month with any data; it "gives the user more freedom but also more responsibility". Strict: the last month for which every earlier month is non-empty; it "ensures continuity in the data". Both are computed as 1/0 rows above the month headers, and one IF picks the mode.

## Considered Options

- Lazy only: a forgotten month silently leaves a gap in every chart.
- Strict only: one late entry hides all the months after it.

## Consequences

- Months are described by flags (base, ignore, empty, completed), so modes and formats share one source.
