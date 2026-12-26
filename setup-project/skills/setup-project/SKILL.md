---
name: setup-project
description: Use when the user wants to start or set up a new project folder for working with Claude. Triggers include "set up this project", "start a new project", "kick off a project", or "setup project". Asks a few questions, then creates a README, a short CLAUDE.md, a first plan in PLAN.md, and only the folders the project needs. Works for any kind of project, not just code. Not for documenting an existing codebase; that's what /init does.
---

# Setup Project

Interview the user briefly, then set up the folder so that they, and any new Claude session, know what the project is for and what happens next.

## Ground rules

- **Never overwrite or move the user's files.** If a file you'd create already exists, show what you'd add and ask first.
- **Ask, then show, then create.** Nothing gets created until the user has seen the list and said yes.
- **Use their answers, not filler.** Don't invent goals, dates, people or constraints. If something wasn't answered, leave it out, or list it as an open question.
- **Keep it small.** Short files get read. Don't create a file or folder "just in case".

## Steps

### 1. Check the folder

Use the current folder, and its name as the working title. Look at what's in it.

- **Wrong place:** if it's the home folder, Desktop, Documents, Downloads, `~/.claude`, or a folder that holds several projects, don't set it up. Ask what to call the project, and offer to create a new folder for it there or somewhere else.
- **Already set up:** if it has a `CLAUDE.md`, `README.md` or `PLAN.md`, say what's there, and offer to fill in only what's missing.
- **Existing work:** if it already has files, read enough to understand them, so you don't ask what they already answer. Work around the folders that exist.

### 2. Interview

Ask these together, in one message:

1. **What's this project for?** Who is it for, and what will be better when it exists?
2. **What does "done" look like for the first version?**
3. **What do you have already, and what's in the way?** Notes, files, deadlines, limits, open questions.

If the user already told you some of this, only ask for the rest. If an answer is too vague to plan from, ask one follow-up. Then offer: "Want to go deeper, or is that enough to start?" Only if they want more, ask about risks, the people involved, tools, and what they've already tried or ruled out.

### 3. Show what you'll create

List the files and folders, and the first plan in full. Ask for a yes or changes.

**Files:** `README.md`, `CLAUDE.md` and `PLAN.md`.

**Folders:** only the ones the answers call for.

| Folder | Holds | Create it when |
|---|---|---|
| `context/` | What Claude reads: research, notes, source files | They have material to bring in |
| `artifacts/` | What Claude makes: drafts, documents, exports | The project produces documents or files |
| `meetings/` | One folder per meeting: notes, transcript, summary | Meetings are part of the work |

For code, use the layout that's normal for that kind of code, and don't add these unless they're useful.

### 4. Create the files

**`README.md`** is the one place that says what the project is.

```markdown
# <Project name>

<What it's for and who it's for, in one or two sentences>

## Done looks like

<The first version, specific enough to tell whether you're there>

## Good to know

- <Deadlines, limits and decisions so far>

## Open questions

- <What nobody knows yet>
```

Leave out any section with nothing in it.

**`CLAUDE.md`** tells Claude how to work here. It loads the README instead of repeating it.

```markdown
@README.md

## How to work here

- The plan is in `PLAN.md`. Read it before starting. Update it as steps finish or the plan changes, without being asked.
- <One line for each folder you created, saying what goes in it>
- <Any rules the user gave for this project>
```

Don't repeat preferences from the user's own `~/.claude/CLAUDE.md`.

**`PLAN.md`** is the path to the first version: 4 to 8 steps, in order. Each one is something you can finish, starts with a verb, and is under 8 words. The first should be small enough to do today.

```markdown
# <What the first version is>

- [~] <The first step>
- [ ] <The next step>
  - [ ] <A smaller step, only if it helps>
```

Use exactly these marks: `[ ]` to do, `[~]` in progress, `[x]` done. Indent smaller steps by two spaces. The My Plan pane reads this format.

### 5. Finish

Say what you created, in one or two lines. If the `my-plan` command is available, mention that `/my-plan` shows the plan beside the chat. Then offer to start on the first step.
