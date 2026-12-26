# Refine Writing Style

A writing guide that learns from you. Claude uses it to write in your voice, then compares its drafts with what you really sent, and suggests what to change in the guide.

![A made-up example: Claude's draft of a product update email, the shorter version that was sent, and the rule Claude suggests adding](docs/example.png)

## Why I built it

I had a style guide, but it described how I meant to write, not how I do write. The best evidence was in my own edits: every line of Claude's that I cut or reworded.

Then I found out my first version had only run once in two months, because I had to remember to ask. So this one keeps a log, and reminds me when it's been a while.

## Install

In a Claude Code terminal session:

```
/plugin install refine-writing-style --marketplace peterdfleming/ai-sundries
```

## Use it

1. Say "set up my writing style." Give it three to five things you wrote and still like, or start with a blank guide.
2. Ask Claude to write something. It uses your guide.
3. Edit the draft the way you normally would, and send it.
4. Paste in what you sent and say "refine my writing style."

To make it a habit, add this to your `CLAUDE.md`:

> When I tell you I've sent or posted something you helped write, run refine-writing-style on it. Don't wait to be asked.

If you forget, that's fine. When it's been more than 30 days since your last review, Claude mentions it once, the next time it writes for you. Nothing runs in the background.

## What you get

| File or skill | What it does |
| --- | --- |
| `~/.claude/writing-style.md` | Your guide. It's plain text, so you can edit it yourself, too |
| `~/.claude/writing-style-log.md` | One line per review: when it ran, and what changed |
| `writing-style` | The skill that uses your guide when Claude writes for you |
| `refine-writing-style` | The skill that improves your guide |

## Different rules for different writing

An email to a friend shouldn't sound like a README. The guide has a short set of rules that always apply, plus a section for each kind of writing you do. The blank one starts with posts, personal emails, work emails, and READMEs. Here's one section, empty:

```markdown
## Work emails

- **How I open:**
- **When I use bullets:**
- **How I ask for something:**
- **Sign-off:**
- **Length:**
- **Example:**
```

You can see the [whole blank guide](skills/refine-writing-style/guide-template.md).

## Example

**This email is made up**, and so is the image at the top. A product manager is telling beta testers about a new export feature.

| | |
| --- | --- |
| **Claude's draft** | "We're excited to share that CSV export is now available in your workspace!" |
| **What they sent** | "CSV export is live. Try it and tell me what breaks." |

They'd made the same kind of cut in their last update, so Claude suggests a rule:

> **Add to Work emails:** "Open with the news, not how we feel about it. End with one thing to try."

They say yes, and the next draft starts that way.

## Good to know

- **It asks before it changes your guide.** You see the exact words first.
- **One edit isn't a pattern.** It waits until it sees something twice, unless you tell it that it's a rule.
- **It only reads what you give it.** It doesn't go looking through your email or files.
- **Leave out anything confidential.** What you paste goes to Claude, like the rest of your chat. Names and private details stay out of the guide.
- **Give it your own writing.** If AI wrote most of a sample, the guide will learn the AI's voice instead of yours.
