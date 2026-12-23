---
name: create-verification-skill
description: Generate a project-local verification skill (.claude/skills/verify-APP/) that launches one of the user's apps, drives it the way a user does, and captures proof that a change works, plus a feature map listing every user-facing feature and how to prove it. Use when the user says "create a verification skill", "make a verify skill for this app", "how do we prove this app works", or when an app has no repeatable way to prove behaviour in the real app. Also use "update the verify skill" / "audit the verify skill" to keep an existing one honest.
---

# Create a verification skill

Adapted from Lauren Tan's pstack (`cursor/plugins/pstack/skills/create-verification-skill`, MIT) for Claude Code.

Every app needs a scripted way to drive the real thing and prove behaviour: launch it, use a feature the way a user would, and capture evidence. This skill writes that as a project-local skill at `.claude/skills/verify-<app>/`. Write it for the next agent, not for a human: it will be read cold, mid-task, by an agent that has never seen the app.

## 1. Interview the repo, not the user

Answer these from the codebase. Only ask the user what you can't observe (usually a test login or which account is safe to use).

- **Surface:** what does a user actually touch? Most of the user's apps are web apps (Vite + React, often with Supabase, some synced with Lovable). Note any secondary surface: an edge function, a CLI, a Drive or email integration.
- **Run:** the dev command from `package.json` or the README, its port (check the repo's CLAUDE.md first, some apps have fixed ports because Caddy owns 8080), env vars, seed data and how sign-in works.
- **Drive:** existing harnesses first: Playwright or Vitest browser specs, scripts in the repo. Otherwise Claude in Chrome for web UIs (load the `claude-in-chrome` skill first), plain `curl` for APIs and edge functions, a tmux session for a CLI.
- **Observe:** what proves it? Screenshots, page text, console messages, network requests, rows in the database, files written.
- **Isolate:** can a verification run use its own port, profile, or test account without touching the user's real data? If not, say so in the generated skill and require a read-only pass or explicit approval before any write to real data.

If the app doesn't build or start as it is, fix that first or report it exactly. A skill written against a broken base teaches wrong steps.

## 2. Generate the skill

Write `.claude/skills/verify-<app>/SKILL.md` with frontmatter (`name: verify-<app>` and a `description` naming the app, the surface and when to reach for it; without frontmatter the skill never loads) and these sections, each filled from what the interview found, with no placeholders left:

- **Launch:** the exact command that starts the app for verification, how to tell it's ready (a log line, the port answering) and how to stop it. If a dev server is already running on the port, check it's this app before reusing it.
- **Doctor:** one read-only check that answers "is this instance worth driving?": process up, the right app on the port, latest code loaded, signed in. Run it first, and again whenever something looks off.
- **Drive:** the recipe with real selectors, routes and commands from this repo, not examples. Prefer stable handles: accessible names and roles, `data-` attributes, route paths. Never coordinates or tab order.
- **Evidence:** what to capture and where it goes. Proof standards:
  - Use the real user path, never internal setters or test-only endpoints.
  - Capture the action and the resulting state, not just the final screen.
  - Check side effects (rows inserted, files uploaded, emails sent) as well as what's visible. A save toast alone is not proof; reload and look again.
  - Check at phone width and at 2000px when layout could be affected.
  - Say which evidence tier the proof reached: seen in the browser, checked through the API or database, or only read in code.
- **Cleanup:** stop only what this run started. Never kill by process name. Remove test data the run created. Leave Claude in Chrome tabs open (the user keeps using them). Cleanup never deletes the evidence; name the folder where proof survives, e.g. `.verify-artifacts/` (add it to `.gitignore`).
- **Helpers:** any script the skill ships is executable and its exact invocation is in the skill body.

## 3. Seed the feature map

Create `.claude/skills/verify-<app>/features/README.md` plus one file per user-facing feature. Start with the top 3 to 5, found from routes, nav items, menus and the app's CLAUDE.md. Follow the shape in [`references/feature-map-example/`](references/feature-map-example/): a README index (baseline preconditions, driving conventions, proof rules, feature list) and one file per feature with exactly four H2s: `Sub-features`, `How to get to it (user POV)`, `Driving it with <harness>`, `Gotchas`.

Each feature file lists every way a user can reach the feature (button, keyboard shortcut, deep link, mobile menu). A proof that drives one convenient entry point is incomplete when the map lists others. Keep implementation details out; name only user paths, stable handles, required state and observable proof.

## 4. Prove the generated skill before handing it over

Run its own instructions end to end once: launch, doctor, drive ONE mapped feature, capture evidence, clean up. After cleanup, confirm the evidence still exists at the named location. Fix whatever fails and run cleanup after every failed attempt too, so broken runs don't leave servers or test data behind. A generated skill that was never executed is a draft, not a deliverable.

Then add one line to the app's CLAUDE.md (and AGENTS.md if it exists): "To prove a change works, use the verify-<app> skill and update its feature map in the same change when UI changes."

## 5. Keeping it honest (when asked to update or audit)

The map rots as the app changes. When the user asks to update or audit it:

1. Fix the index: missing, extra, duplicate or dead feature files.
2. Read the source behind each feature file yourself and flag drift with file citations. Only if the user has authorised separate agents for this work may you divide the read-only checks among helpers within the approved limit.
3. Drive every feature live at least once. Doctor before the first drive and after any failed one.
4. Triage each problem: wrong description is doc drift (fix the map); working behaviour the harness can't drive is a harness gap (fix the skill); behaviour that's actually broken is a product bug (report it, never paper over it in the map).
5. Edit only the verify skill's own folder. Report the outcome as **clean**, **changed** (what you fixed) or **blocked** (exactly what stopped you).

## Reply

The skill's path, the features mapped, the one feature proven end to end with where its evidence lives, and anything you couldn't verify and why.
