# Daily Review

Claude reads your Claude Code sessions from the day before and saves what you learned as a few short nuggets. You choose which folders it never reads.

![A made-up example of a Daily Review finding three learning nuggets from yesterday's sessions](docs/example.png)

## Why I built it

Reflection is a powerful tool for self-improvement. This builds a few minutes of it into every morning.

The more we learn about AI, the more we find there is to learn. And the harder it is to retain it all.

So one of the first things I built in Claude Code was a system to capture and reinforce what I'm learning. It finds the moments where something surprised me, changed how I think, or just plain taught me something new.

I share the nuggets with my team, reread them when I need a refresher, or use them to help write something.

Knowing the review is coming also changed how I work. I started leaving notes inside sessions for my future self to find.

## Install

You need Python 3.8 or newer. In a Claude Code terminal session:

```
/plugin install daily-review --marketplace peterdfleming/ai-sundries
```

## Use it

1. Say "daily review" in the morning.
2. The first time, it asks where to keep your log and which folders to never read.
3. Read your nuggets. Ask Claude to change or drop any of them.
4. During the day, leave yourself a note in any session: "Note for daily review: ..." It'll be there tomorrow.

Missed a few days? It picks up where the last log ended, going back up to a week.

## What it looks for

| Nugget | What it is |
| --- | --- |
| **Built a thing** | You made something you can use again |
| **First time** | You tried something new |
| **Surprise** | It didn't go the way you expected |
| **Changed my mind** | You understand something differently now |
| **New habit** | You started doing something another way |
| **Good question** | You asked something that opened a new direction |
| **Dead end** | It didn't work, and it's worth remembering why |

## Example

**These sessions are made up**, and so is the image at the top. Here's one nugget from the log:

> ### Built a thing: A checklist from my own mistakes
>
> I kept forgetting the same details when I handed designs to engineers. I had Claude go through the questions they'd asked me and turn them into a six-line checklist. Now I run it before every handoff.
>
> **Could become:** a post about letting your mistakes write your checklist

Each log also has a one-line summary of the day and a list of the sessions it covers. An index keeps all the one-liners together.

## Your privacy

This tool reads your conversations, so here's exactly what it does:

- **A script enforces your private folders.** If a session worked in one, mentions its path, or ran a command that pointed at it, the whole session is left out. Claude only sees how many were skipped.
- **It won't start without an answer.** You have to name your private folders or say you don't have any.
- **It leaves out more than it needs to.** One mention of a private folder skips the whole session, even if the rest was fine.
- **It goes by folder, so it can miss things.** If Claude searched a bigger folder and pulled in something from a private one without naming it, the script can't tell.
- **It can't recognize a private topic.** If you talk about something sensitive in an ordinary folder, Claude will read it. It's told to keep other people, company secrets and passwords out of the log, but check before you share one.
- **The script only reads your sessions.** It makes no network calls. It hides common types of keys and passwords, but not every kind. What it shows Claude goes to Claude, like anything else in a session.

The privacy rules have [tests](tests/test_sessions.py), which run on made-up sessions.

## Good to know

- It only sees Claude Code sessions saved on this computer.
- Your settings are in `~/.claude/daily-review.json`. To change them, ask Claude to set up Daily Review again.
- Very long sessions get cut short, but your notes are always included.
