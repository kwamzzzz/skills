# Chart switches are tick cells, not form checkboxes (rebuild decision)

He uses form-control checkboxes linked to TRUE/FALSE cells. Excel for Mac draws them with a heavy box and a tiny broken tick, so on a Mac they don't look like the video. The rebuild uses one Calibri cell per switch, "🗹 Budget" or "☐ Budget", picked from a dropdown. 🗹 (U+1F5F9) draws as a plain box with a bold tick on Mac. ☑ draws as a gray emoji there. The cells sit inside a gray frame in the same compact layout as his panel. Calculations still holds a TRUE/FALSE switch per tick, so his chart logic is unchanged.

## Considered Options

- Keep the form checkboxes: his exact technique, and click-to-tick, but they look wrong on a Mac.
- Excel's newer in-cell checkboxes: they didn't render in this Excel build.

## Consequences

- A switch takes two clicks (open the dropdown, pick ☑ or ☐) instead of one.
