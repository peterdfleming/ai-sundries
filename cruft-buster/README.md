# Cruft Buster

**Your harness is gettin' slimy...who ya gonna call?**

Cruft Buster finds what's gone stale in your Claude Code setup (your harness: the skills, agents and rules you've built up), then cleans it up. Nothing in your setup changes until you say yes.

![A green terminal screen where the command /cruft-buster scatters into bits of code](docs/cruft-buster.jpg)

## Why I built it

Over time, your harness grows barnacles. Rules contradict each other, links go dead, and old instructions fix problems the latest models don't have.

Claude Code's `/doctor` command does a great job at some of the cleanup...but I found I wanted a bit more. So I built this.

There's some overlap: `/doctor` flags unused skills, and `/doctor prompt-audit` looks for outdated and conflicting instructions. Cruft Buster also looks for agents you don't use and plans you forgot about, puts everything in one report, and keeps a log of each cleanup.

## Install

You need Python 3. In a Claude Code terminal session:

```
/plugin install cruft-buster --marketplace peterdfleming/ai-sundries
```

## Use it

1. Run `/doctor` first. It handles the basics.
2. Open Claude Code in the folder you want to audit and say "bust the cruft".
3. Read the report, then choose: clean up everything, pick what to change, or keep it all.
4. Enjoy that fresh feeling.

## What it checks

| Check | What Claude looks for |
| --- | --- |
| **Unused agents** | Agents you haven't used in 90 days |
| **Unused skills** | Skills you rarely use. It asks about ones that may still matter, like a once-a-year tax skill |
| **Dead references** | Instructions that point to files or skills that don't exist |
| **Contradictions** | `CLAUDE.md` files that tell Claude two different things |
| **Stale plans** | Plans that are finished, or untouched for 60 days |
| **Outdated rules** | Rules the current model would follow anyway, like "think step by step" |

## What you get back

A report saved in your project, with:

- Every proposed change, where it is, and why
- A separate list of things only you can decide
- The full text of anything it wants to cut, so you can put it back

## Example

**This setup is made up**, and so is the image. It belongs to a designer working on a mobile app.

![A made-up example of Claude auditing a messy setup, then asking what to clean up](docs/example.png)

The report spells out each change:

> ### 8 things to clean up, 2 for you to decide
>
> | Finding | Where | Proposed change |
> | --- | --- | --- |
> | Two agents unused in 90 days | `icon-critic`, `feature-namer` | Archive them |
> | Skill unused in 90 days | `persona-maker` | Turn it off |
> | Drafts go in two different places | Two `CLAUDE.md` files | Keep the mobile app rule |
> | File names have two formats | Two `CLAUDE.md` files | Keep date first |
> | Color guide is missing | `mobile-app/CLAUDE.md` | Cut the line |
> | `screenshot-resizer` skill doesn't exist | `mobile-app/CLAUDE.md` | Cut the line |
> | Plan is finished | `plans/dark-mode.md` | Archive it |
> | Rules patch old model habits | `~/.claude/CLAUDE.md` | Cut two lines |
>
> **Your call:** The `annual-survey` skill has no recent uses, but it's a once-a-year skill. The onboarding plan hasn't changed in 150 days, but "Test with new users" is still open.
>
> **Kept on purpose:** "Never email customers without asking me first" and the accessibility rules.

## Good to know

- **It reads your session history.** A script opens your Claude Code transcripts on your computer to count skill and agent use. It prints counts, dates and names, not what you said. The script makes no network calls, but Claude sees what it prints.
- **It archives instead of deleting.** Agents and plans get moved, skills get turned off, and cut text is saved in the report.
- **It can be wrong.** Whether a rule is outdated is a judgment call, so read the report before you say yes.
- **It doesn't count plugins.** The usage check covers your own skills and agents, not ones that came from plugins.
- **It adds a folder.** Reports and a log go in `cruft-buster/` in your project.
