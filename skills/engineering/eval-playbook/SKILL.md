---
name: eval-playbook
description: Test a skill change (or a prompt, CLAUDE.md rule or agent instruction) blind before keeping it. Runs the old and new versions on the same organic task with candidate agents that don't know they're being tested, has one blinded judge score them, checks transcripts for what each agent really read, and recommends whether to promote the change. Use when the user says "eval this skill", "run the eval playbook", "test this skill change", "is the new version better", or after editing a skill the user wants checked before relying on it.
---

# Eval playbook

Adapted from Lauren Tan's pstack (`cursor/plugins/pstack/skills/poteto-mode/playbooks/eval.md`, MIT) for Claude Code.

A skill edit affects every future session, so test it like the experiment it is. A fix written from one bad session tends to overfit that session; the eval catches that before it ships. The whole design fights one failure mode, the observer effect: an agent that knows it's being evaluated behaves differently.

**You own the experiment design. Plan, blind, run, synthesize.**

## Permission before execution

Estimate the number of candidates, judges and expected cost before running anything. Only if the user has authorised separate agents for this work may you start candidates or judges, within the agreed budget. Without approval, prepare the rubric and run a solo check if useful. Label it self-checked and stop before the blind experiment. Do not claim an independent result.

## Blinding rules (non-negotiable)

- No `eval`, `test`, `judge`, `experiment`, `rubric`, `score`, `compare`, `benchmark`, `candidate`, `variant` or `arena` in any folder, file or prompt a candidate sees.
- The candidate prompt reads like something the user would actually type. State the goal, never the meta.
- Never ask a candidate to list which skills, rules or files it used. Grade that from what it really did.
- Folder and file names look like a real project (`~/…/scratchpad/harbour-notes/`), never `variant-a/`.
- Candidates never learn other candidates exist.
- The judge knows it's judging, but sees outputs only under neutral labels (`Output 1`, `Output 2`…), never which version or model produced them.
- Comparing two versions: one judge scores every output in a single pass, on one scale.

## Steps

1. **Frame.** Say what's under test (old vs new version of which skill) and what success looks like. Write a rubric of 3 to 6 concrete criteria. The rubric is for the judge only.
2. **Build sanitized workspaces.** One folder per candidate in the scratchpad directory, each a realistic project with the version under test in place. Put the skill where an organic task would find it, e.g. the project's `.claude/skills/<name>/SKILL.md` with a line in its `CLAUDE.md` pointing to it, plus any files the task needs (a draft memo, a small app, a messy folder). Workspaces for the two versions are identical apart from the skill.
3. **Write one organic prompt.** What the user would type, e.g. "proofread the memo in ~/…/harbour-notes before I send it to the client". Same prompt for every candidate, changing only the folder path.
4. **Run the candidates in parallel.** One message, several Agent calls, so they run at the same time. Use the same model for both versions (otherwise you're testing the model, not the skill), and 2 or 3 runs per version when the behaviour is noisy. Obtain fresh approval before exceeding the agreed limit.
5. **Run one blinded judge.** A different model from the candidates (e.g. candidates on `opus`, judge on `sonnet` or `fable`). Give it the rubric and every output under neutral labels in shuffled order. Keep the label-to-version key to yourself.
6. **Check the chain from transcripts, not self-report.** Subagent transcripts are at `~/.claude/projects/<project-slug>/<session-id>/subagents/agent-<id>.jsonl` for this session only; never read other sessions or projects. For each candidate, list the files it actually opened (Read calls, `cat`/`sed`, Skill loads) and whether it really followed the skill. A candidate that never opened the skill tells you about the skill's description, not its body.
7. **Read every output yourself** end to end and compare with the judge's verdict. If you disagree, suspect the rubric before your own judgment, and say so.
8. **Clean up** the scratch workspaces, keeping the outputs and the verdict until the user has decided.

## Reply

- What was tested and the rubric.
- Per-output notes (with the version revealed now), including what each candidate actually read.
- The judge's verdict and your own read, with any disagreement.
- A recommendation: promote, revise (and what to change), or drop.

the user reads the outputs before accepting the verdict, so link or quote them. Never edit the real skill as part of the eval; promoting the winner is a separate step the user approves.
