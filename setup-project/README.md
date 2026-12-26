# Setup Project

Start a new project with Claude without starting from a blank folder. It asks you three questions, then writes the project's README, the instructions for Claude, and your first plan.

![A made-up example of Claude asking about a cookbook project, then showing the files and plan it will create](docs/example.png)

## Why I built it

I was setting up every new project by hand, and doing it a little differently each time. I wanted one step that works the same way every time.

## Install

In a Claude Code terminal session:

```
/plugin install setup-project --marketplace peterdfleming/ai-sundries
```

## Use it

1. Make an empty folder for your project and open Claude Code in it.
2. Say "set up this project."
3. Answer three questions: what it's for, what "done" looks like, and what you have already.
4. Look over the list of files and the plan. Change anything, then say yes.

It works for any kind of project: a cookbook, a workshop, a research question, an app.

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

- **It asks before it creates anything,** and it won't overwrite files you already have.
- **It won't make things up.** If you don't know something yet, it goes under "Open questions".
- **For code that already exists,** use Claude Code's built-in `/init`, which reads the code and writes a `CLAUDE.md` for it.
