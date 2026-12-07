# Skills

Agent skills I use with Claude Code. Small, plain, easy to change.

## ⭐ Professional Excel Design

**[professional-excel-design](skills/excel/professional-excel-design)**

Makes Excel workbooks look like a designer built them.

It first sizes the job, so it never does too much:

- **Tidy**: fix a messy sheet.
- **Report**: something people read.
- **Tool**: something people come back to (a budget, a tracker, a dashboard).

Then it works through six rules: structure, noise, sections, clarity, colour, contrast.

Learned from [The Office Lab](https://www.youtube.com/@TheOfficeLab) videos, rebuilt in real Excel, one video at a time. 50+ small moves inside: [see them all](skills/excel/professional-excel-design/MICRO-SKILLS.md).

```
Make this spreadsheet look professional.
Build me a budget I can update every month.
I want to track my savings and debts monthly.
```

## Engineering

| Skill | Use it to |
|---|---|
| [app-checks](skills/engineering/app-checks) | Give an app one `npm run check` so sloppy code can't ship. |
| [house-style](skills/engineering/house-style) | Keep every app you build to the same rules. |
| [mistake-to-rule](skills/engineering/mistake-to-rule) | Turn a correction into a check, so it never happens again. |
| [show-proof](skills/engineering/show-proof) | Make Claude prove every claim with saved evidence. |
| [create-verification-skill](skills/engineering/create-verification-skill) | Make a skill that runs your app and proves a change works. |
| [eval-playbook](skills/engineering/eval-playbook) | Test a skill change blind before you keep it. |
| [app-first-principles](skills/engineering/app-first-principles) | Work out everything an app must have before it's built, and approve it card by card. |
| [visualise](skills/engineering/visualise) | Give every card on a checklist page a picture you get at a glance. |
| [structure-project](skills/engineering/structure-project) | Set up a new project's folders and a short filing guide from the agreed plan, before building. |
| [structure-project-retro](skills/engineering/structure-project-retro) | Reorganise an existing project safely: trace what depends on each path, propose, wait for approval, then verify. |

## Productivity

| Skill | Use it to |
|---|---|
| [call-notebooklm](skills/productivity/call-notebooklm) | Get the full text of a long video, page or PDF through NotebookLM. |
| [matter-file-organiser](skills/productivity/matter-file-organiser) | Turn a messy document folder into a clean, named, versioned one. |

## Install

Claude Code:

```bash
/plugin marketplace add kwamzzzz/skills
/plugin install kwamzzzz-skills@kwamzzzz
```

Or copy one skill:

```bash
git clone https://github.com/kwamzzzz/skills
cp -r skills/skills/excel/professional-excel-design ~/.claude/skills/
```

## Thanks

- [The Office Lab](https://www.youtube.com/@TheOfficeLab) for the Excel method.
- [Matt Pocock](https://github.com/mattpocock/skills) and [poteto](https://github.com/poteto) for showing how to write skills.

MIT licence.
