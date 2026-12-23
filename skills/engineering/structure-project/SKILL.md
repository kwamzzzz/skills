---
name: structure-project
description: Scaffold a new project's folders and a short filing guide from the agreed brief, after /grill-with-docs and before any implementation.
disable-model-invocation: true
---

# Structure project

Give a new project a layout that a person or agent can navigate without guessing: a short entry point that routes to what's needed, shared rules and references kept apart from per-run work, and nothing more than the agreed work calls for.

The decisions are already made. You turn them into folders and a **routing guide**, then stop.

## Rules

For document and media projects, map references, versions and shared locations. Skip build and deployment questions that do not apply. Keep placeholders out of folders that ship to users.

- **Reuse.** The brief, glossary, decisions and agent instructions that exist are the single source of truth. Point at them; never write a second glossary, a second instructions file, or a copy of a feature map.
- **Earn every folder.** Create a folder only when something goes in it now or the brief names it. No empty categories to match a template.
- **Root stays browsable**: entry docs plus the files the chosen tools require at the root.
- **Numbered stages only for genuinely sequential work** (stage 2 cannot start until stage 1's output exists). Each stage folder gets a short README saying what it **reads**, **does**, **writes**, and **when to stop**.
- **Additive only.** Moving, renaming, overwriting or deleting an existing file is out of scope: stop and point to `/structure-project-retro`.

## Steps

### 1. Gather the agreed decisions

- **Reads:** the conversation, then the files `/grill-with-docs` left (brief, glossary, decision records), any existing `README`, `CLAUDE.md` / `AGENTS.md`, feature map, and the current file tree.
- **Does:** extract purpose, stack and tools, how it runs, how it ships.
- **Stop when** you can state those four in a line each, with the file or message each came from. A gap that changes the structure (e.g. build step or no build step, where it is hosted) gets one question; a gap that doesn't gets a sensible default you name in the report.

### 2. Draw the boundary

- **Reads:** step 1's facts and the chosen tools' own conventions (the folder a framework serves from, where it writes build output, which files must sit at the root). The tools' docs and config are the authority here.
- **Does:** sort the project into three groups:
  - **Runs locally**: source, scripts, tests, dev config.
  - **Served or deployed**: exactly what reaches users. For a no-build site this can be one dedicated served folder. For a build-based app, keep source apart from generated output; generated output is never hand-edited and usually ignored by version control.
  - **Stays out of the boundary**: secrets, notes, research, drafts, history, per-run outputs.
- **Stop when** every kind of file the brief implies has a group, and the served group holds nothing from the other two.

### 3. Choose the homes

- **Reads:** steps 1–2.
- **Does:** pick one home for each kind of file: current reference (docs, specs, design notes), historical material (superseded drafts, old decisions), per-run outputs (generated reports, exports, logs), plus the served or source folders from step 2. Merge homes the project is too small to need apart. Use numbered stages only under the rule above.
- **Check the plan against the tree.** If any home would move, rename, overwrite or delete an existing file, stop here and tell the user to run `/structure-project-retro`.
- **Stop when** every kind of file has exactly one home and the plan is additive.

### 4. Scaffold and write the routing guide

- **Does:** create the folders. Give each a first file that isn't product code (a stage README, a short README stating its purpose). The served or deployed folder is the exception: anything in it ships, so leave it empty or use a placeholder like `.gitkeep`, and describe it in the routing guide instead. Add ignore rules for generated output and per-run outputs if the project uses version control.
- **Writes:** the routing guide, as a short section in the existing entry doc (`CLAUDE.md`, `AGENTS.md` or `README`, whichever the project's agents read). Create one entry doc only if none exists. The guide holds:
  - a "putting a new file here?" table: kind of file → folder
  - what must stay out of the served or deployed folder, and why
  - pointers to the glossary, decisions and feature map, one line each
- Proceed without asking for approval: the user agreed these decisions in the brief. No before-and-after tree.
- **Stop when** every folder in the guide exists, every folder you created is in the guide, and no pre-existing file changed (compare the tree, or `git status`, against step 1).

### 5. Report and stop

Tell the user, in a few lines: the folders created, where the routing guide lives, any defaults you assumed, and anything left to decide. Then stop. Implementing the product is the next piece of work, not this one.
