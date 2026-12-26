# Adapt Idea

**For dealing with shiny AI objects.**

Found a cool AI skill, prompt or workflow? Give Claude the link. It checks what you already have, tells you whether the new thing is worth it, and shows you how to make it fit.

![A made-up example of Claude reviewing a seven-agent design tool and keeping one small part of it](docs/example.png)

## Why I built it

People are doing so many creative things with AI. New skills, workflows and prompts every day, and many of them are impressive.

Most of them are built for someone else's job.

I was spending too much time chasing things that looked cool but didn't fit my situation. So I built a skill to help me stop doing that.

## Install

In a Claude Code terminal session:

```
/plugin install adapt-idea --marketplace peterdfleming/ai-sundries
```

## Use it

1. Find something shiny.
2. Open Claude Code in the project where you'd use it, paste the link, and say what you liked about it.
3. Ask "should I use this?"
4. If it's still worth exploring, work out the details together.

Step 2 matters. The part you liked is often a small piece of the whole thing.

## What it does

| Step | What Claude does |
| --- | --- |
| **Learns about the original** | Reads what it does, who it was built for, and what it needs to run |
| **Checks what you have** | Looks through your skills, agents and `CLAUDE.md` files for something that already does the job |
| **Checks it's safe** | Looks for scripts that run on their own, send your files somewhere, or ask for passwords |
| **Tells you if it's worth it** | Gives one verdict, and the smallest change that gets you what you want |

## What you get back

One of five verdicts:

| Verdict | When |
| --- | --- |
| **Skip it** | You won't use it enough, or it's more work than it saves |
| **Already covered** | You have something that does this, or Claude does it by itself |
| **Adopt as is** | It fits without changes |
| **Adapt it** | Good idea, built for someone else. Take the useful part |
| **Different approach** | There's a simpler way to get what you want |

## Example

**This tool and setup are made up**, and so is the image at the top. A product designer finds "Design Council", where seven AI agents debate your design. What they liked was the accessibility check.

> **Verdict: Adapt it.** You want one of the seven agents, and you already have a good place to put it.
>
> - **What it does:** Seven agents debate every design change an engineering team makes.
> - **What you want from it:** A quick accessibility check before you share a screen.
> - **What you already have:** Your `design-feedback` skill checks hierarchy, words and states, but not accessibility.
> - **Watch out for:** The installer sets up a script that uploads your screenshots to an outside server. Don't run it.
>
> **What this looks like for you:** Add one check to `design-feedback`:
>
> > 4\. **Accessibility:** Is the text easy to read against its background? Are buttons big enough to tap? Does anything rely on color alone?
>
> Want me to add it?

## A real one

I ran the viral [grill-me](https://github.com/mattpocock/skills/tree/main/skills/productivity/grill-me) skill through this. It was too heavy for most of my work, and too focused on engineering, but the core idea was worth something. We stripped it down and rebuilt it as [Keep Me Honest](../keep-me-honest/).

## Good to know

- **It's skeptical on purpose.** Expect to hear "skip it".
- **Nothing gets installed or changed until you say yes.**
- **The safety check isn't a guarantee.** Claude reads what it can open, and it can miss things. Only install tools from people you trust.
- **It goes well with [Cruft Buster](../cruft-buster/).** This one keeps clutter out. That one clears out what got in.
