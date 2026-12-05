# Glossary: app-first-principles

**Fundamentals**: what the person using an app of a given kind is actually trying to get done. Everything else on the checklist traces back to one of these.

**Baseline**: the features every leading app of that kind has, each serving a Fundamental. Approved Baseline items get built.

**Because**: the plain-English reason a feature is on the checklist, naming the Fundamental it serves. A feature without a Because is dropped.

**Nice to have**: features some leading apps have but users wouldn't miss. Shown, but built only if ticked.

**Opportunity**: a need the leading apps fail to meet, backed by real quotes from reviews or forums. Shown, but built only if ticked.

**Checklist**: the page the user approves before a build: Baseline, Nice to have and Opportunities, each with its Because.

**Retrospective**: the Checklist run against an app that already exists, marking each item ✅ have it, ⚠️ half-done or ❌ missing. The end-of-build check is a Retrospective.

**Proven**: seen working in the running app, with proof saved. An item that is only in the code is "in code, not proven", never ✅.

**Part**: one familiar kind of app inside a bigger app (e.g. the video editor inside a screen-recording app). An app with no obvious competitors is split into Parts, and each Part is compared against its own leading apps. Each Part is marked Deep (full research) or Light (Baseline only).

**Joins**: the places where Parts hand over to each other (e.g. a finished recording opening in the editor). They are checked against Fundamentals, since no competitor shows how they should work.

**Shared piece**: something many kinds of app need and that works the same way everywhere (e.g. sign-in, saving). Kept in the Library and never re-researched.

**Library**: saved research the skill reuses: one entry per kind of app (e.g. video editor) and one per shared piece (e.g. sign-in).
