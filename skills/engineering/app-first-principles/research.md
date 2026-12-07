# Research: leading apps and Opportunities

`scripts/reviews.py` (in this skill's folder) does the fetching. Every command prints one JSON line per app or review; save the output to a file in the scratchpad and work from that.

## Sources, in order

| Source | How | Notes |
|---|---|---|
| App Store (iPhone and Mac) | `reviews.py find "<kind>" [--mac]`, then `reviews.py apple <id> --wishes` | Up to 500 reviews per app per country; the script reads us, gb, ca and au. No login. |
| Google Play | `reviews.py play-find "<kind>"`, then `reviews.py play <package> --wishes` | Needs a one-time install (the script prints the command). Unofficial, so it can break; if it does, carry on without it and say so. |
| Company forums | WebSearch for `"<app>" feature request`, `"<app>" "wish it had"`, `<app> community ideas` | Adobe Community, KDE Discuss, vendor forums. Read the threads with WebFetch. Good for desktop apps. |
| Hacker News | `reviews.py hn "<kind> wish"` | Best for developer tools and business software. |

Reddit, G2, Capterra, Product Hunt and Trustpilot block automated reading (tested 4 Dec 2026). Use only what WebSearch shows from them, and only if it quotes a real person.

## Picking the leading apps

Take the 5 apps with the most ratings for the Part's kind on the platforms in the user's answer (Mac app → `--mac`; phone → iPhone and Google Play; web → WebSearch for "best <kind>" lists, then check each app exists). Add any app the user named. Drop apps that are a different kind under the same search term. List them by name on the Checklist page so the user can see what their app is measured against.

## Mining Opportunities

1. Pull `--wishes` reviews for each leading app (low-star reviews and requests).
2. Read them all and group them by the unmet need behind them, not the words used ("can't add more than 4 overlays" and "need more picture-in-picture layers" are one need).
3. Count each group across apps. A need several apps' users ask for beats one app's quirk.
4. Drop: bugs in one app (crashes, a broken update), price and ads complaints, and needs the Baseline already covers. Those aren't Opportunities.
5. Keep the top 8 at most. For each: the need in one plain line, how often it came up ("asked for in 23 of 900 reviews across 4 apps"), and 2–3 short verbatim quotes with star rating, source and link.
