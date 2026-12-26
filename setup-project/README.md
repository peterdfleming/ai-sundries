# Setup Project

Point it at an empty folder, or one you've been throwing things into. It sorts what's there, asks you a few questions, and writes the project's README, the instructions for Claude, and your first plan.

![A made-up example: three loose files about a help center search project become an organized folder with a README, instructions for Claude, a plan, and a meeting summary](docs/example.png)

## Why I built it

I was setting up every new project by hand, and doing it a little differently each time. I wanted one step that works the same way every time.

What I like most is that you don't have to use it at the very beginning. I usually have a folder already, with some random stuff in it: a meeting transcript, a Word doc, maybe a PDF. I run this on that folder, and the jumble turns into a nice, clean project.

## Install

In a Claude Code terminal session:

```
/plugin install setup-project --marketplace peterdfleming/ai-sundries
```

## Use it

1. Open Claude Code in your project's folder. It can be empty, or already have files in it.
2. Say "set up this project."
3. Answer up to three questions: what it's for, what "done" looks like, and what you have already. It skips anything your files already answer.
4. Look over the plan, and where each file will go. Change anything, then say yes.

It works for any kind of project: an app, a redesign, a research question, a workshop.

## Start with a mess

The picture at the top is a made-up software project: a better search for a help center. It starts as three files dropped into a folder: a call transcript, a brief and a PDF of support tickets.

Claude reads all three first, so it already knows most of what it needs. Then it shows you where each file would go and what the plan looks like. Once you say yes, it files everything and writes the meeting summary.

## What you get

| File or folder | What it's for |
| --- | --- |
| `README.md` | What the project is, what "done" looks like, and what's still undecided |
| `CLAUDE.md` | How Claude should work here. It loads the README, so nothing is written twice |
| `PLAN.md` | Your first 4 to 8 steps |
| `context/` | What Claude reads: notes, research, source files |
| `artifacts/` | What Claude makes: drafts, documents, exports |
| `meetings/` | Notes, transcript and summary for each meeting |

You only get the folders your project needs.

Every new session starts by knowing what the project is and where the plan lives, so you don't have to explain it again.

## See your plan while you work

This goes with [My Plan](../my-plan/), which adds a pane beside your chat. Setup Project writes `PLAN.md` in the format My Plan reads, so you can install both, run `/my-plan`, and watch the steps get checked off.

## Example

Here's the `PLAN.md` for that same made-up project:

```markdown
# A help center search that finds answers

- [~] List the 50 most common searches
- [ ] Find the searches with no results
- [ ] Sketch the new results page
- [ ] Build a clickable prototype
  - [ ] Include a "no results" page
- [ ] Test it with five customers
- [ ] Fix what confused them
- [ ] Hand it off to engineering
```

And this is the whole `CLAUDE.md`:

```markdown
@README.md

## How to work here

- The plan is in `PLAN.md`. Read it before starting. Update it as steps finish or the plan changes, without being asked.
- `context/` holds background to read: the brief and the support tickets.
- `meetings/` has one folder per meeting, with its transcript and summary.
```

## Good to know

- **It asks before it creates or moves anything.** You see where each file would go first. It won't rename, overwrite or delete your files, and it leaves code where it is.
- **It reads what's in the folder.** Take out anything you don't want Claude to see before you run it.
- **It won't make things up.** If you don't know something yet, it goes under "Open questions".
- **For code that already exists,** use Claude Code's built-in `/init`, which reads the code and writes a `CLAUDE.md` for it.
