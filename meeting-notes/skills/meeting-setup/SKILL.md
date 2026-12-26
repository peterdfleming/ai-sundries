---
name: meeting-setup
description: Use to set up or change how Meeting Notes works - "set up meeting notes", "connect my calendar for meeting prep", "add Sam to my regulars", "save these questions for one-on-ones", "change where my meeting notes go". A short conversation that saves the user's choices in one text file. Not for writing a brief or a summary.
---

# Meeting Setup

Saves the user's choices in `~/.claude/meeting-notes.md`, a plain file they can read and edit. Meeting prep and summaries follow it.

Everything here is optional. If they skip it all, prep and summaries still work from the project's files.

## If the file already exists

Read it, and change only what they asked for. Show the change, and save it after a yes.

## First-time setup

Ask one question at a time, in plain words. Say at the start that there are four, that any can be skipped, and that nothing is saved until the end.

### 1. "Where should I look people up?"

First see what's really available, without opening anything: the tools connected in this session (calendar, booking, email, contacts, CRM, notes), and whether this is a Mac. Offer only those, plus files they may have. For example:

- **Calendar or booking app:** the time, who's invited, and any note
- **Email or messages:** how the meeting came about, and when they last talked
- **Contacts app on a Mac:** job, company and links
- **LinkedIn export:** a folder they downloaded from LinkedIn, with connections and messages
- **CRM:** a connected one, or a spreadsheet or database file
- **Past meeting notes:** a folder

If they want something that isn't connected, say so, and that it can be added here once it is. Don't install or connect it yourself.

Try each one they pick, once, so you know it works. Tell them first, since the computer may ask for permission. Look up one person they name, and show only that it worked and what kind of details came back.

- **Contacts (Mac):** `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/find_person.py" contacts "<name>"`
- **LinkedIn export:** `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/find_person.py" linkedin "<name>" --export "<folder>"`. It takes one export, or a folder that holds several, and uses the newest. If they don't have one: on LinkedIn, it's under Settings, Data privacy, "Get a copy of your data".

If one fails, say why in a line, leave it out, and carry on.

### 2. "Who do you meet with regularly?"

These people get a light brief: no background, just the questions and anything unfinished from last time. Take names, and how often they meet if offered.

### 3. "Do you have questions you always ask?"

One set for each kind of meeting, like one-on-ones, user interviews or networking calls. A set can also hold something they always say, like how they describe a project. Keep their words exactly. If they have none, offer to draft a short set for one kind of meeting, and let them change it.

### 4. "Where do you keep meeting notes?"

The default is `meetings/<date>-<topic>/` in each project, holding `prep.md`, the transcript and `summary.md`. If they do it differently, take their folder and file names. Also ask where to save meetings that don't belong to a project.

## Save it

Show the whole file, and save it after a yes. Leave out any section they skipped.

```markdown
# Meeting Notes settings

## Where to look people up

Read only. Look in these places, and nowhere else without asking.

| Where | How | Use it for |
| --- | --- | --- |
| Contacts app | the plugin's lookup | Job and company |
| LinkedIn export | the plugin's lookup, `<folder>` | Profile link, past messages |

## Regulars

- <Name>, <how often>, uses "<question set>"

## Question sets

### <Kind of meeting>

- <Question>
- Say: <something they always say>

## Where notes go

- **In a project:** <folder and file names>
- **Everything else:** <folder>
```

**Never put a password, key or token in this file,** or anyone's details beyond the names of regulars. Connected apps handle their own sign-in.

Finish by telling them what's set up, what didn't work, and to say "prep me for my next meeting" to try it.
