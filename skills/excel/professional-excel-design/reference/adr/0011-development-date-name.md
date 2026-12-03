# Develop against a named date, switch to TODAY() last

Formulas never call `TODAY()`. They use the name `Current_Date`, fixed to 15 Mar 2022 while he builds, and only at the very end is it set to `=TODAY()`. Every test (days passed, the current month, "0 days ago") then gives the same answer each time it is run, and the whole tool can be checked at any date by changing one name.

## Consequences

- To test any date, set `Current_Date` to it, check the results, then set it back to `=TODAY()`.
