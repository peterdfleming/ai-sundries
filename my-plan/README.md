# My Plan: a custom pane for Claude Code

**This one changes Claude Code itself.** My Plan adds a new pane to the interface, right beside your chat, with a live view of your project's plan. As Claude checks things off, you watch it happen.

Most add-ons teach Claude something new. This one gives you something new to look at.

![A made-up example of a Claude Code chat with the My Plan pane open beside it](docs/example.png)

## Why I built it

On longer projects, the plan scrolls away. I'd lose track of what was done and what was next, then dig back through the chat or ask Claude to tell me again. I wanted the plan to stay put, so I built a place for it.

It turns out you can add your own panes to Claude Code. This one is about 100 lines of code, so if you've been thinking about making your own, it's a good one to take apart. Start with [`hooks/register.tsx`](hooks/register.tsx).

## Install

In a Claude Code terminal session:

```
/plugin install my-plan --marketplace peterdfleming/ai-sundries
```

## Use it

1. Ask Claude to keep the plan in a file called `PLAN.md` in your project folder.
2. Run `/my-plan` to open the pane.
3. Get to work. The pane follows along.

To make it a habit, add this to your `CLAUDE.md`:

> When we agree on a plan with several steps, keep it in `PLAN.md` in this folder. Update it as steps finish or the plan changes. Don't wait to be asked.

## What it shows

| In `PLAN.md` | In the pane |
| --- | --- |
| `# Ship the new signup flow` | The plan's title |
| `- [x] Sketch the new flow` | ✅ Done |
| `- [~] Build the prototype` | ⏳ In progress |
| `- [ ] Add analytics` | ⬜ To do |
| Two spaces before the dash | A step under the one above it |

You'll also get a count, like "4 of 10 done". The status line shows a short version: `Plan 4/10 · now: Build the prototype`.

## Example

This is the whole file behind the picture at the top. It's plain text, so you can edit it yourself, too.

```markdown
# Ship the new signup flow

- [x] Find where people drop off
- [x] Interview five new users
- [x] Sketch the new flow
- [~] Build the prototype
  - [x] Email step
  - [~] Team invite step
  - [ ] Error messages
- [ ] Test it with five users
- [ ] Add analytics
- [ ] Release to 10% of signups
```

## Good to know

- **It stays out of the way.** The pane only opens when you run `/my-plan`.
- **It only reads.** It checks `PLAN.md` every two seconds and never changes it. Claude does the updating, so the plan is only as current as the file.
- **It follows the session's folder.** If Claude moves into another folder partway through, the pane looks for a `PLAN.md` there.
- **No pane? No problem.** Where Claude Code can't show panes, `/my-plan` prints the plan in the chat.
