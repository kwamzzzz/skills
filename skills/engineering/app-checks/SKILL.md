---
name: app-checks
description: Give an app one `npm run check` (ESLint, typecheck, Playwright tests where they fit) wired into a pre-commit hook, so Claude can't finish or commit sloppy code. Use when starting any new app, when working in an app with no `check` script, or when the user says "set up checks", "add ESLint/Playwright", or "make this app not sloppy".
---

# App checks

Every app gets one `check` command that a computer runs, so quality never rests on Claude remembering to look. Best paired with a Claude Code Stop hook that runs `npm run check` before Claude ends a turn. The hook does nothing until the app has a `check` script; this skill adds it.

## 1. Read the app first

Package manager (npm, pnpm, bun), framework (static, Vite + React, Next), TypeScript or not, how it starts (dev command and port), and what already exists: lint config, tests, CI, `AGENTS.md`/`CLAUDE.md`, a `verify-<app>` skill. Build on what is there; replace nothing that works.

## 2. ESLint (every app with JavaScript or TypeScript)

- Flat config `eslint.config.js` with `@eslint/js` recommended.
- TypeScript: `typescript-eslint` strict, and `tsc --noEmit` in `check`. React: `eslint-plugin-react-hooks`.
- No-build sites whose scripts share globals: read the shared names from the files instead of a hand-kept list.
- Each mistake that has happened twice becomes a rule whose message names the fix (`no-restricted-syntax` / `no-restricted-imports` with `message`). Use the `mistake-to-rule` skill.
- Fix what the first run finds, or show the user each finding; never silence a rule to get green.

## 3. Playwright (apps with a UI a visitor uses)

- `@playwright/test`, `playwright.config.js` with `webServer` running the app's own dev command on its own port, and `channel: 'chrome'` (uses the installed Google Chrome, no browser download).
- One test per user-facing feature that a script can judge: the visitor's path in, the resulting state out. Take them from the app's `verify-<app>` feature map (create it with `create-verification-skill` if missing). Leave to the verify skill what needs eyes.
- Skip Playwright for apps with no UI (scripts, libraries, docs). Say so in `AGENTS.md`.

## 4. One `check` and the pre-commit hook

- `package.json` scripts: `lint`, `test`, and `check` running every check in order (lint, typecheck, tests, any repo checks).
- Make the active pre-commit hook run the project's check command and propagate failure. Preserve existing Husky or custom steps. If no hook exists, add a versioned hook with a documented installation step.
- `.gitignore`: `node_modules/`, `test-results/`, `playwright-report/`.

## 5. Steering

In `AGENTS.md` (with `CLAUDE.md` containing `@AGENTS.md`): the `check` command, and a table of each rule beside what enforces it. When a check enforces a rule, delete the sentence that said it.

## 6. Prove it before handing over

- `npm run check` passes.
- Break one thing on purpose for each kind of check (a name used before it is declared, a feature a test covers), confirm `check` goes red with a useful message, then restore it and confirm `git diff` shows nothing left over.
- In a disposable copy, verify the active hook blocks a commit with a planted fault and allows a clean commit. Confirm existing steps still run.
- Report: what each check covers, the deliberate breaks and how they failed, anything skipped and why, and the VS Code extensions that show the same results (`dbaeumer.vscode-eslint`, `ms-playwright.playwright`).
