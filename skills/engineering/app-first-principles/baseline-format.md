# BASELINE.md format

Saved in the app's project folder after the user approves the Checklist. Plain English, because the user reads it too. Only the items they ticked; leave out what they unticked.

```markdown
# Baseline: <App name>

Approved by the user on <date> from the Checklist page <page link>.
This is the definition of done: every item below must work, Proven in the running app, before the build is finished.

## Who it's for
<one line from step 1>

## <Part name> (Deep | Light)
Compared against: <leading apps>

### Fundamentals
1. <Fundamental>: <one line>

### Baseline
- [ ] **<Item>**: <what it does>. Because <reason>. (serves Fundamental <n>)

### Nice to have (ticked)
- [ ] **<Item>**: ... Because ...

### Opportunities (ticked)
- [ ] **<Item>**: <the need>. Because users ask for it: "<one quote>" (<source>)

## Joins
- [ ] **<From> → <To>**: <what should happen>. Because <reason>.

## Shared pieces
- [ ] **<Piece>: <rule>**. Because <reason>.

## Notes
- <item>: <their note from the page>
```

In a Retrospective, keep the same shape and put the status at the front of each line instead of the empty box: `✅`, `⚠️ <what's missing>`, `❌` or `🔍 in code, not proven`. Items the user ticked to fix stay as `- [ ]` until fixed and Proven.
