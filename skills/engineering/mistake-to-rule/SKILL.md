---
name: mistake-to-rule
description: Turn a correction into something that stops the mistake happening again, enforced by structure (a shared component, a type, a lint, a test, a Claude Code hook) wherever possible, with a written rule only as the last resort, then prove the check catches the real mistake. Use when the user corrects Claude ("you did X again", "this should never happen", "don't ever do that", "make this a rule", "mistake to rule"), when the same correction comes up a second time, or when the user asks to find the mistakes agents keep repeating in an app.
---

# Mistake to rule

Adapted from Lauren Tan's pstack (`correct` and `principle-encode-lessons-in-structure`, MIT) for Claude Code.

Written instructions are easy to miss: the reader has to notice, remember and comply. A structural check enforces the rule without anyone's cooperation. Assume every future contributor is an agent that sees only the files it opened, copies the nearest example, and takes the shortest path that works. Change the repo, or the setup, so that agent can't make this mistake.

## 1. Fix the mistake itself

Fix the instance the user pointed at first, so the work keeps moving.

## 2. Name the class

Restate it as one line: the general mistake, not this instance ("cards built inline instead of using the shared card", not "the Visited page card was wrong"). If it's ambiguous, confirm the wording with the user.

- **One-off** (a slip unlikely to recur): fixing it is enough. Say so and stop.
- **Pattern** (it has happened twice, or the user says never again): continue.

When asked to sweep an app, read recent commits, reverts, review comments, CLAUDE.md/AGENTS.md and workaround comments, group the mistakes into classes, and treat each class that has happened twice.

## 3. Check for an existing rule

Look in the app's CLAUDE.md and AGENTS.md (especially a `## Rules and what enforces them` table), the `house-style` skill, Claude's memory folder, and the relevant skill. If a written rule already existed and the mistake happened anyway, it's a repeat: text didn't work, so this time it must go up a level.

## 4. Fix the class at the strongest level that works

Try these in order and stop at the first that fits:

1. **Make it impossible by design.** One owner for each piece of state, one supported way to do each job, one shared component instead of copies. Delete the old way and any dead code an agent would copy.
2. **Make it fail to compile.** Types that can't represent the bad state.
3. **Make it fail a check whose error names the fix.** A lint rule, a script in `package.json`, a CI step, or a Claude Code hook for agent behaviour (e.g. blocking `git add -A` or `git push --force`; use the `update-config` skill). The error message says what to use instead. If the pattern is already common, fail only on new occurrences.
4. **Test the behaviour.** A test that would fail if the mistake came back. A test that still passes when everything it calls returns nothing is not a test.
5. **Write it down, last, only for judgment calls.** Pick the right home:
   - This app only: the app's CLAUDE.md and AGENTS.md.
   - Every web app the user builds: hand it to the `house-style` skill ("Adding a new rule").
   - A skill that misbehaved: edit that skill, in its own change, not tangled into feature work (and update its Novice skill page).
   - How Claude works with the user in general: a `feedback` memory file.
   Make the rule prominent and include an example of the failure.

If the fix is structural, use only the structural fix. The written instruction was the symptom.

## 5. Prove it

Include a nearby valid case that must pass. Record both outcomes, the tested revision and an owner for anything left unproven. If an incident register exists, link the original finding to the new check and its evidence.

Show the new check catches the real mistake: on a scratch branch or copy, recreate the original bad code or command, run the check, and confirm it fails with a message that names the fix. Restore and confirm it passes. Run the same command that CI or the hook runs. A check never seen failing is unproven; say so if you couldn't prove it.

## 6. Record it

Keep a `## Rules and what enforces them` table in the app's CLAUDE.md (mirrored in AGENTS.md):

| Rule | Enforced by | Added |
|---|---|---|
| Use `PlaceCard` for every place card | Lint `no-restricted-imports` + shared component | 2026-10-10 |

Drop a row once its mistake can no longer happen (e.g. the old API was deleted). Exceptions go on the offending line with a reason and a date, and only with the user's approval.

## Approval

Fixes inside an app's repo follow that app's usual rules for committing and pushing (one commit per mistake class). Changes that affect everything (global hooks in `~/.claude/settings.json`, skills, house style, memory) are shown to the user first and applied on their yes.

## Reply

For each mistake class: the evidence, the level you chose and why a stronger level didn't work, how you proved the check fails on the real mistake, and where the rule is recorded.
