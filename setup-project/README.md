# Setup Project

Point it at an empty folder, or one you've been throwing things into. It sorts what's there, asks you a few questions, and writes the project's README, the instructions for Claude, and your first plan.

![A made-up example of Claude asking about a cookbook project, then showing the files and plan it will create](docs/example.png)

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

It works for any kind of project: a cookbook, a workshop, a research question, an app.

## Start with a mess

Say you've been dropping things into a folder about a school garden (this one's made up):

```
garden/
├── call transcript.txt
├── Garden proposal.docx
└── soil report.pdf
```

Afterward, everything has a place:

```
garden/
├── README.md
├── CLAUDE.md
├── PLAN.md
├── context/
│   ├── Garden proposal.docx
│   └── soil report.pdf
└── meetings/
    └── 2027-03-04-kickoff-call/
        ├── call transcript.txt
        └── summary.md
```

It read all three files first, so it already knew what the project was about. It also wrote the meeting summary.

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

**This project is made up**, and so is the image at the top. Someone wants to make a neighborhood cookbook. After three questions, this is their `PLAN.md`:

```markdown
# A printed cookbook with 40 recipes

- [~] Write the recipe request
- [ ] Send it to all 60 households
- [ ] Collect and sort the recipes
  - [ ] Check every one for allergens
- [ ] Test the ten trickiest recipes
- [ ] Lay out the pages
- [ ] Get two printing quotes
- [ ] Send it to the printer
```

And this is the whole `CLAUDE.md`:

```markdown
@README.md

## How to work here

- The plan is in `PLAN.md`. Read it before starting. Update it as steps finish or the plan changes, without being asked.
- `context/` holds the recipes people send in. Don't change those files.
- `artifacts/` holds the pages you make.
```

## Good to know

- **It asks before it creates or moves anything.** You see where each file would go first. It won't rename, overwrite or delete your files, and it leaves code where it is.
- **It reads what's in the folder.** Take out anything you don't want Claude to see before you run it.
- **It won't make things up.** If you don't know something yet, it goes under "Open questions".
- **For code that already exists,** use Claude Code's built-in `/init`, which reads the code and writes a `CLAUDE.md` for it.
