# Meeting Notes

Covers both ends of a meeting. Before, Claude writes a one-page brief with your questions at the bottom and room to type notes. After, it turns the transcript and your notes into a summary.

![A made-up example: live notes typed under two questions in a brief, next to the summary Claude wrote from them and the transcript](docs/example.png)

## Why I built it

I read a brief once, right before the meeting. During the meeting I only need the questions, and somewhere to type. So the background goes at the top, the questions go at the bottom, and I take my notes right there.

My notes also catch things a transcript doesn't, like what mattered to me. The summary uses both.

## Install

In a Claude Code terminal session:

```
/plugin install meeting-notes --marketplace peterdfleming/ai-sundries
```

## Use it

**Before**
1. Open Claude Code in your project's folder and say "prep me for my meeting with the design team tomorrow."
2. Read the brief, and change any questions you like.

**During**

3. Keep the brief open, and type notes under each question.

**After**

4. Paste in the transcript, or point to the file, and say "summarize this meeting."

You can use either half on its own.

## What you get

Everything about a meeting stays in one folder:

| File | What's in it |
| --- | --- |
| `prep.md` | The background, your questions, and the notes you typed |
| The transcript | The original, unchanged |
| `summary.md` | Decisions, actions, what's worth knowing, and what's still open |

It uses the same `meetings/` folder as [Setup Project](../setup-project/), so they work well together.

## Example

**This meeting is made up**, and so is the image at the top. A product team is reviewing checkout on phones.

During the meeting, you type this under two of your questions:

```markdown
- **Do we keep guest checkout?**
  - yes. support really wants it
- **When do we release?**
  - march 16
```

The transcript never mentions support, and it says March 9. So the summary includes:

```markdown
## Decisions

- Keep guest checkout. Support asked for it *(from your notes)*

## Still open

- Release date: the transcript says March 9, and your notes say March 16. Which is right?
```

## Good to know

- **It's written to be shared.** It softens opinions about people, and leaves out health, family and pay. If it leaves something out, it tells you in the chat.
- **Share the summary, not the whole folder.** The transcript and your notes still have everything in them.
- **An idea isn't a decision.** If something wasn't clearly agreed, it goes under "Still open".
- **It never changes or deletes your transcript or your notes.**
- **It asks before it looks further.** It uses your project's files, and checks with you before opening your calendar, email or the web.
- **It doesn't record meetings.** Bring a transcript from whatever you already use, and make sure people know they're being recorded.
- **Transcripts can be sensitive.** What you paste goes to Claude, like the rest of your chat. Check your company's rules first.
