---
name: structure-project-retro
description: Safely reorganise an existing project - read-only survey, dependency trace, before/after proposal, explicit approval, then apply, verify and leave a filing guide.
disable-model-invocation: true
---

# Structure project (retro)

For existing documents, inventory every file before proposing moves. Keep uncertain items in place. Flag possible duplicates without deleting them. Show old and new paths, missing destination folders and affected references. After explicit approval, log each move and check references. Stop on conflicts. For an approved rollback, check that the old paths are free and reverse the logged moves in reverse order.

Make an existing project easier to navigate without breaking anything that depends on where files sit today. Every path is a possible **dependency**: code, docs, scripts, tests, deployment, URLs and links held outside the project.

The approval gate is the core of this skill. Steps 1–3 change nothing. Steps 4–6 apply only what the user explicitly approved.

## Principles

- **Guidance before moves.** If a line in the routing guide removes the guess, write that instead of moving the file.
- **One home per kind of file**: current reference, historical material, per-run outputs, and source or served content each in a distinct place; shared rules and references apart from per-run work.
- **Root stays browsable**: entry docs plus the files the tools require there.
- **Numbered stages only for genuinely sequential work**, each with a README saying what it reads, does, writes, and when to stop.
- **Point, don't copy.** The routing guide links to the existing glossary, decisions and feature map.

## Steps

### 1. Survey (read-only)

- **Reads:** the file tree (skip dependency and generated folders), `README`, `CLAUDE.md` / `AGENTS.md`, glossary, decisions, feature map, deploy and build config, and in-progress work (`git status`, uncommitted changes, open branches).
- **Does:** note what already works and keep it. List each **guess point**: a place where a person or agent would have to guess where a file goes, which copy is current, or what a folder is for.
- **Stop when** each guess point is written down with the paths that show it.

### 2. Trace dependencies

For each change you're considering, find everything that relies on the current path:

- **Code:** imports, file reads, asset paths, config entries.
- **Docs:** links, embedded images, instructions that name the path.
- **Scripts and tests:** package scripts, build and CI config, fixtures.
- **Deployment:** the served or published folder, build output folder, hosting config, redirects. On a site, a path inside the served folder *is* a URL: moving the file changes the address. If a URL must change, put a redirect in the proposal where the host supports one.
- **Outside the project:** shared links, bookmarks, other repos or tools that read this path, handoffs to other people. These usually cannot be verified from here: flag them as **unverified**.

Search by the path, the folder name and the file name; relative links hide from exact-path searches. If a change can be replaced with routing guidance, drop the move.

- **Stop when** every candidate change has its dependents listed, or is marked unverified, or is dropped in favour of guidance.

### 3. Propose and stop

Show the user, in your message itself (the user reads only what you write there):

1. **Before tree**: the real current tree of the affected area, in a code block.
2. **After tree**: the same area as proposed, including the items that stay put, with moves marked. Both trees appear in every proposal, however short.
3. **Changes table**: each change (from → to), why, whether its URL changes (work it out from the served folder: a file that moves but stays at the same place relative to the served root keeps its URL), the dependents it updates, its risk, and the check that proves it worked.
4. **Unverified**: dependencies you could not confirm, and what breaks if they exist.
5. **Guidance-only fixes**: guess points solved by the routing guide without a move.

Then stop and ask for explicit approval. Approval is the user clearly saying to go ahead with these changes (all, or named ones). A question, an answer to your question, or a request to revise is not approval: answer or revise, show the updated proposal, and ask again.

### 4. Apply only what was approved

- Make the approved changes and update their dependents in the same pass. Use `git mv` where the project is under git, so history follows the file.
- Leave unrelated work alone: no edits to files outside the plan, no reverting or tidying someone's in-progress changes, no commits unless asked.
- A change that turns out bigger than proposed (an extra dependent, a URL you missed): stop, report it, and get approval for the new scope.

### 5. Verify

- Search for every old path and name: zero hits, except deliberate history.
- Check links in the affected docs resolve.
- Load each affected URL (local server or preview) and confirm it serves, or redirects as approved.
- Run the project's own checks (build, tests, lint, `check` script).
- **Stop when** each check has passed with its output in hand, or is listed as failed or not run.

### 6. Filing guide and report

- **Writes:** a short routing guide in the existing entry doc (create one only if none exists): a "putting a new file here?" table of kind of file → folder, what stays out of the served or deployed folder, and one-line pointers to the glossary, decisions and feature map.
- **Report:** what changed, which checks passed (with the command), what failed, and what was **not verified**, especially external links and handoffs.
