# Keep Me Honest

Give Claude something you think is finished. Get a fresh look at the blind spots and biases you've stopped seeing, before you send it.

![A made-up example of Claude reviewing a proposal and finding five problems](docs/example.png)

## Why I built it

When I've worked on something for a while, I get too close to it. I have blind spots, and I miss things that would be obvious to someone else.

Biases also compound. If I build one into my work, then read it back later, it feels like proof, and I double down. I think AI does the same thing.

So this is a fresh perspective that checks for both. It's there to answer one question: am I falling for my own bullshit?

## Install

In a Claude Code terminal session:

```
/plugin install keep-me-honest --marketplace peterdfleming/ai-sundries
```

## Use it

1. Finish your draft. This is for the last look, not the first one.
2. Start a new session, especially if Claude helped you write it. Otherwise it's checking its own thinking.
3. Give it to Claude as a file or pasted text. It works on emails, plans, proposals, presentations, workshops and decisions.
4. Say "keep me honest."

It helps to say who will read it and what you want them to do.

## What it checks

| Check | What Claude asks |
| --- | --- |
| **Bias** | Is this treating its own conclusion as proof? What evidence was left out? |
| **Blind spots** | Whose view is missing? What would be obvious to an outsider? |
| **Gaps** | What obvious question does this fail to answer? |
| **Assumptions** | What's stated as fact that's really a guess? |
| **Consistency** | Do the numbers, dates and claims agree? |
| **Risk** | What could go wrong that this doesn't address? |
| **Audience** | Could the reader take it differently from how you meant it? |
| **Simplicity** | Would a simpler version work as well? |

To make the list, a problem has to pass two tests: Claude can point to it, and can say what goes wrong if you ignore it.

## What you get back

One of three verdicts, then each problem with why it matters and a suggested fix:

| Verdict | When |
| --- | --- |
| **Clean** | No real issues. Send it. |
| **A few things to address** | It holds up. Fix these first. |
| **Real problems here** | Something central doesn't hold up. Don't send it yet. |

## Example

**The app, the beta and the numbers are made up**, and so is the image at the top. The draft is an email asking a leadership team to approve a customer beta of a new scheduling app.

> **Verdict:** Real problems here. The plan can't serve the customers it invites.
>
> **1. There aren't enough people to run it**
> - **What it is:** You're inviting 120 customers on day one. Six people, at 45 minutes a setup call, can finish about 30 in four hours.
> - **Why it matters:** Most customers would be stuck waiting, and the email promises that "nobody will have to wait long."
> - **Suggested fix:** Start with 30 customers, or find more people before you ask for approval.
>
> **2. Nothing about privacy**
> - **What it is:** The beta copies customers' calendars into the new app, with no mention of who can see them or when they're deleted.
> - **Why it matters:** It's likely to be leadership's first question.
> - **Suggested fix:** Say who has access, and what happens to the data when the beta ends.
>
> **3. The budget doesn't add up**
> - **What it is:** The total says $7,500. The three items add up to $8,500.
> - **Why it matters:** They could approve too little, or stop trusting the other numbers.
> - **Suggested fix:** Change the total to $8,500, or cut $1,000.
>
> **4. The date is wrong**
> - **What it is:** March 14, 2027 is a Sunday, not a Monday.
> - **Why it matters:** The team and the customers could plan for different days.
> - **Suggested fix:** Change it to Monday, March 15.
>
> **5. It never asks for approval**
> - **What it is:** The subject line says "Approval", but the email ends with "Let us know what you think!"
> - **Why it matters:** You could get friendly comments instead of a decision.
> - **Suggested fix:** End with "Please approve the start date, the customer list and the budget by [date]."

When there's nothing to fix, the whole review is short:

> **Verdict:** Clean. The new date, the reason and what people need to do are all clear.

## Good to know

- It reviews. It's told not to edit or send anything unless you ask.
- It can miss things, and it can be wrong. You make the final call.
- For code, use Claude Code's built-in `/code-review` instead.

## Credit

Inspired by Matt Pocock's [grill-me](https://github.com/mattpocock/skills/tree/main/skills/productivity/grill-me), which interviews you about a plan while you're still working it out. Keep Me Honest is for the other end, when you think you're done.
