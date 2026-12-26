![Pete Fleming beside the words "AI tools for product and design people. Figuring it out as we go."](docs/banner.png)

# ai-sundries

Hi, I'm Pete. I work with product and design teams, and I build small AI tools when something bugs me: a cluttered Claude setup, losing track of a plan, sketchy Instagram ads, falling for my own bullshit.

They're mostly for Claude Code, and you don't need to be an engineer to use them. I share what I'm learning on [LinkedIn](https://www.linkedin.com/in/peterfleming/).

## The tools

| Tool | What it does |
| --- | --- |
| [Cruft Buster](cruft-buster/) | Finds what's gone stale in your Claude Code setup, then cleans it up |
| [My Plan](my-plan/) | Adds a custom pane to Claude Code that shows your project's plan, live, beside the chat |
| [Keep Me Honest](keep-me-honest/) | A fresh look at finished work, to catch the blind spots and biases you've stopped seeing |
| [Adapt Idea](adapt-idea/) | Checks a shiny AI skill or workflow against your own setup, and tells you whether it's worth having |
| [Daily Review](daily-review/) | Reads yesterday's Claude Code sessions and saves what you learned as short nuggets |
| [Setup Project](setup-project/) | Turns an empty folder, or a messy one, into a project: files sorted, instructions for Claude written, and a first plan |
| [Refine Writing Style](refine-writing-style/) | Builds a guide to how you write, and keeps improving it by comparing Claude's drafts with what you send |
| [Meeting Notes](meeting-notes/) | Briefs you before a meeting, gives you a place for live notes, and turns the transcript and your notes into a summary |
| [Product Check](product-check/) | Tells you whether that Instagram ad is a scam, a markup, or a fair deal |

## Before you install

Expect opinions, and don't just take my word for it. Give Claude the link to a tool and ask:

> Read everything in this folder. Do you see any security or privacy problems with installing it on my computer?

It's a good habit with anything you install from the internet. It won't catch everything, but these are all short, so you can read them yourself, too.

## Install

Each tool installs on its own. In a Claude Code terminal session, run the line for the one you want:

```
/plugin install cruft-buster --marketplace peterdfleming/ai-sundries
```

```
/plugin install my-plan --marketplace peterdfleming/ai-sundries
```

```
/plugin install keep-me-honest --marketplace peterdfleming/ai-sundries
```

```
/plugin install adapt-idea --marketplace peterdfleming/ai-sundries
```

```
/plugin install daily-review --marketplace peterdfleming/ai-sundries
```

```
/plugin install setup-project --marketplace peterdfleming/ai-sundries
```

```
/plugin install refine-writing-style --marketplace peterdfleming/ai-sundries
```

```
/plugin install meeting-notes --marketplace peterdfleming/ai-sundries
```

```
/plugin install product-check --marketplace peterdfleming/ai-sundries
```

In the Claude desktop app, click **+** next to the prompt box and choose **Add plugins** (or **Plugins**, then **Browse plugins**). Add `peterdfleming/ai-sundries` as a marketplace, then pick a tool. If you don't see a way to add it, use the terminal line above. Tools you install there work in the desktop app, too.

## License

[MIT](LICENSE)
