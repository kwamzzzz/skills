---
name: matter-file-organiser
description: >-
  Audit a messy document folder and rebuild it into a clean, Microsoft
  Teams / SharePoint–ready structure: rename every file to the firm naming
  convention, group like-with-like, version drafts correctly from their real
  metadata, and sort everything into logical numbered subfolders — always
  delivered as a brand-new folder, never by reordering the original. Use this
  whenever the user wants to tidy, audit, clean up, restructure, reorganise,
  rename, or "sort out" a matter / deal / project / case folder, asks to
  "apply our naming convention", "put like with like", fix document versions,
  build a deal bible, or migrate files onto Teams or a shared drive — even if
  they just point at a folder and ask for a clean version of it. Prefer this
  skill over ad-hoc renaming whenever more than a handful of files are involved.
---

# Matter File Organiser

## What this does

Turn a messy folder of documents into a clean, Teams/SharePoint-ready structure:
every file renamed to the firm convention, grouped like-with-like, drafts
versioned correctly, sorted into logical numbered subfolders — delivered as a
**brand-new folder**, with the original left untouched.

## The one rule that matters most

**Never reorganise inside the original folder, and never just mirror its existing
subfolders.** Always design the ideal structure from scratch and build it in a
*new* folder, copying files across. Two reasons this matters: (1) the original is
the user's safety net — if anything is mislabeled or misfiled, they can always go
back; (2) the existing structure is usually the *problem* (that's why they asked),
so inheriting it defeats the purpose. Think "if we'd set this matter up correctly
on day one, what would it look like?" — then build that.

If the user asks you to fix the original in place, gently redirect: duplicate-then-
reorder traps you in the old structure. A fresh build keyed off the approved table
is cleaner and reversible.

## Workflow

Work through these phases in order. For a small folder (a dozen or two files) do
it all inline. For a large or version-heavy folder, lean on the workflow pattern
in "Scaling up" below.

### 1. Inventory the target folder

Locate the folder and read everything in it, recursively, including metadata —
filenames alone lie (see "Versioning" below). Use the bundled script:

```bash
python3 scripts/inventory.py "/path/to/messy folder" --json /tmp/inv.json
# add --text-dir /tmp/txt to also dump full docx text for version analysis
```

It records, per file: path, size, modified time, and for Word files the internal
created/modified dates, revision count, tracked-changes flag, a content hash (to
spot true duplicates), and the cover-page text. This is the evidence base for
naming, versioning, and de-duplication.

### 2. Audit → propose a table, and get approval before building

Produce a table **in chat** and wait for the user to approve or adjust it. Never
start moving files before they have seen the plan. Columns:

| Current file | Proposed name | Target subfolder | Status / version | Notes |

Group like-with-like in the table's ordering. Flag anything you're inferring
(unknown parties, ambiguous versions), genuine duplicates, junk, and out-of-scope
items (e.g. precedents from other matters). This table *is* the deliverable the
user reviews; the rebuild just executes it.

### 3. Design the structure fresh

Ignore the legacy folders. Design a clean taxonomy:

- **Numbered top-level folders** (`01 - …`, `02 - …`) so they sort logically on
  Teams.
- **Shallow** — top level plus one or two sub-levels; avoid one-file folders.
- **Like-with-like** — every version of one instrument lives together (all drafts,
  redlines, execution and signed copies of the Statutes in one place, etc.).
- **Separate the streams** — live deal documents, due diligence, counterparty/KYC
  material, signed/executed originals, internal notes, and precedents/reference
  from other matters each get their own area. Live documents must never be mixed
  with reference or precedent material.

### 4. Build the new folder

Create a new sibling folder (e.g. `<Name> (Clean Rebuild)` or `<Name> - Teams`)
and copy each file in under its convention name using the bundled builder:

```bash
python3 scripts/build_from_mapping.py --src "/path/to/original" \
  --dest "/path/to/New Folder" --map /tmp/map.json
```

`map.json` is a list of `{ "src": "<original relpath>", "dest": "<new relpath incl. filename>" }`.
The builder creates folders, copies (never moves — the original stays intact),
suffixes any name collision with ` (duplicate copy)`, skips junk (`~$…`,
`.DS_Store`), and reports coverage, collisions, and any Teams-illegal names left.

### 5. Add an index document at the root

Drop a short "START HERE" index at the top of the new folder so anyone opening it
cold understands the layout. Include: the naming convention, the folder map (with
file counts), any version lineage you reconstructed, and open items / flags. A
Word `.docx` is the right format for a firm — use the `docx` skill to build it. If
that's unavailable, a Markdown `README` is a fine fallback.

### 6. Verify

Prove the rebuild is sound before reporting done:

- File count in the new folder equals the original minus the junk you dropped —
  account for every file.
- Zero orphans: every source file landed somewhere.
- Re-scan for Teams-illegal characters and empty folders.

Report the counts plainly. If something didn't reconcile, say so.

## Naming convention (default — use the user's own if they have one)

Pattern: `[Type of Document] - [Party A] - [Party B] [Status] - YYYY-MM-DD`

- **Status** sits in square brackets, **before** the date. Drafts are versioned
  `[Draft v1]`…`[Draft vN]`; later stages use `[Execution Version]`, `[Signed]`,
  `[Final]`. Add `[Tracked Changes]`, `[Clean]`, `[Comparison …]`, `[Redline]`,
  `[Reference]`, `[KYC]` where they help.
- **Date = the date that draft/version was produced** (from internal metadata),
  *not* the agreement/"made on" date.
- Separator is a plain **hyphen** (Teams-safe and clean).
- Tag language variants `(FR)` / `(EN Translation)` when a document exists in both.
- **Single-party documents** (statutes, resolutions, certificates, IDs) use
  `[Type] - [Entity] [Status] - Date`. The two-party form doesn't fit them.
- **Static reference / KYC documents** (passports, certificates, organograms): the
  file's timestamp is just when it was copied, so a date is usually meaningless —
  drop it rather than invent one.

## Versioning when filenames lie

Draft filenames are notoriously unreliable — the same document is often saved as
"v1.1", "v3.1" and "final final" on the same day. Don't trust the filename tag.
Rebuild the true sequence from evidence: internal created/modified dates, revision
counts, tracked-changes status, the cover-page date, and content hashes (identical
hash = genuine duplicate). Assign one clean `v1…vN` line in chronological order.
Where a document has a long history, split it into `First Drafts` / `Final Drafts`
and keep comparison/redline renditions in their own sub-bucket — they aren't
standalone versions.

## What to delete vs keep

Be conservative — you're organising, not pruning. Only ever remove Word lock/temp
files (`~$…`), `.DS_Store`, and empty folders. **Keep every real document**, even
suspected duplicates — you usually haven't diffed their contents. Where two files
would collide on name, keep both and suffix one. Surface byte-identical duplicates
(the inventory's content hash finds them) so the user can prune them deliberately.

## Teams / SharePoint safe names

These break on Teams/SharePoint and must be fixed in the new structure: the
characters `: * ? < > | / \`, leading or trailing spaces, and names that are only
dots. An ampersand `&` is fine. Watch for `/` inside an intended folder name — it
silently creates a nested folder; replace it with ` - `.

## Scaling up (large or version-heavy folders)

When the folder is big (50+ files), has tangled draft histories, or the right
taxonomy is genuinely arguable, do the classification, alternative layouts and final review yourself in separate passes. Only if the user has authorised separate agents for this work and approved their access to these documents may you use the following options within that permission:

- **Read in parallel** — one agent per ambiguous document to classify true
  version/status/maturity from full text (resolves "which v4.1 is real?").
- **Design panel** — a few agents each propose a taxonomy from a different
  organising principle (deal phase / document type / deal-bible), then a judge
  synthesises the best single structure.
- **Map then critic** — assign every file to a folder, then an adversarial agent
  checks completeness (no orphans, like-with-like respected) before you build.

This is the same shape used to produce a high-confidence result the first time;
skip it for small jobs where inline reasoning is plainly enough.

## Bundled scripts

- `scripts/inventory.py` — recursive inventory + Word metadata/hash/cover-text
  extractor. Run first.
- `scripts/build_from_mapping.py` — builds the new folder from the approved
  mapping (copy, collision-safe, junk-skipping) and self-verifies coverage and
  illegal names. Run last.
