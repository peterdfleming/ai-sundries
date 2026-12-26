# Meeting Notes

Covers both ends of a meeting. Before, Claude looks up who you're meeting and writes a one-page brief, with your questions at the bottom and room to type notes. After, it turns the transcript and your notes into a summary.

![A made-up example: live notes typed under two questions in a brief, next to the summary Claude wrote from them and the transcript](docs/example.png)

## Why I built it

I read a brief once, right before the meeting. During the meeting I only need the questions, and somewhere to type. So the background goes at the top, the questions go at the bottom, and I take my notes right there.

My notes also catch things a transcript doesn't, like what mattered to me. The summary uses both.

![A made-up example: a brief for a call with Lena Ortiz, showing how the meeting came about, her background from Contacts and LinkedIn, and the questions](docs/brief.png)

## Install

In a Claude Code terminal session:

```
/plugin install meeting-notes --marketplace peterdfleming/ai-sundries
```

## Set it up

Say "set up meeting notes." Claude asks four questions. You can skip any of them, and change your answers later.

| Claude asks | What you get |
| --- | --- |
| **Where should I look people up?** | Who they are, how the meeting came about, and when you last talked |
| **Who do you meet with regularly?** | A shorter brief for them: just the questions, and anything unfinished from last time |
| **Do you have questions you always ask?** | A saved set for each kind of meeting, like one-on-ones or user interviews, in your words |
| **Where do you keep meeting notes?** | Files saved in your folders, with your names |

Your answers are saved in a text file you can edit: `~/.claude/meeting-notes.md`.

You can also skip setup. It then works from your project's files and what you tell it.

### What it can connect to

| Where | What you need |
| --- | --- |
| Contacts app on a Mac | Your permission, the first time |
| LinkedIn connections and messages | Your data export, unzipped. On LinkedIn, it's under Settings, Data privacy, "Get a copy of your data" |
| Calendar, booking app, email or CRM | An app that's already connected to Claude |
| Spreadsheets and past notes | The file or folder |

The Contacts and LinkedIn lookups are built in, and need Python 3. The others depend on the app you've connected, so setup tries each one with you and tells you if it doesn't work.

## Use it

**Before**
1. Say "prep me for my call with Lena tomorrow."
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
| `prep.md` | Who you're meeting, how you got here, your questions, and the notes you typed |
| The transcript | The original, unchanged |
| `summary.md` | Decisions, actions, what's worth knowing, and what's still open |

It uses the same `meetings/` folder as [Setup Project](../setup-project/), so they work well together.

## Example

**This meeting is made up**, and so are the people in both images. A product team is reviewing checkout on phones.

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
- **It only looks where you chose.** It asks before searching anywhere else, including the web.
- **It only reads.** It never changes a calendar, contact or message, and never contacts anyone.
- **It checks it has the right person.** If two people share a name, it asks which one before opening any messages.
- **LinkedIn exports go out of date.** Download a new one now and then, or someone's job may be old.
- **It doesn't record meetings.** Bring a transcript from whatever you already use, and make sure people know they're being recorded.
- **Transcripts can be sensitive.** What you paste goes to Claude, like the rest of your chat, and so does what it looks up. Check your company's rules first.
