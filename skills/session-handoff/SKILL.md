---
name: session-handoff
description: Write a complete handoff so a fresh chat can pick up the work with nothing lost. Captures decisions, the user's exact words on rulings, every question asked and whether it was answered, files touched, dead ends, text from pasted images, running state, git state, and a paste-ready message to start the next chat. Use when the user says "session handoff", "hand off", "wrap up this session", "save where we are", "I'm done for the day", or "summarize before I clear".
license: MIT
metadata:
  author: Watson Saintsulne
  version: "1.0.0"
---

# Session Handoff

Produce a handoff so complete that a fresh chat (or a cleared one) resumes the work as if it had been here. The test of a good handoff: the next Claude never has to ask the user "what were we doing", never repeats a dead end, never needs a screenshot pasted again, and can recover any detail the summary missed.

This is a context-handoff document, not a status report. The reader is a future instance of Claude. The user reads it too, so keep it plain, but build the structure for resumption.

## When to use it

Use it when the user says "session handoff", "hand off", "wrap up this session", "save where we are", "I'm done for the day", "summarize before I clear", or something close to those.

Offer a handoff when the user signals they are leaving after multi-step work ("I'm closing the laptop", "let's pick this up tomorrow"). Offer once, in one line. Do not write it until they say yes.

Skip it for trivial one-shot sessions (one email, one factual question).

## How to build it

1. **Build the file list from what you did this session.** List every file you created, edited, or relied on, with its full path and why the next chat needs it. If you are unsure whether you touched something, check the conversation, not your memory.

2. **Recover early details before you write.** Long sessions blur at the start, so the first requests are the easiest to lose. Re-read the conversation from the top. In Claude Code, the session transcript is saved under `~/.claude/projects/<folder>/<session-id>.jsonl`. If you can run commands, search it with `grep` for the first request, the user's rulings, numbers, and file names you are unsure of. Read only what you need and never paste the transcript into the handoff.

3. **Transcribe every image first**, while the images are still in the chat. See "Visual transcription" below.

4. **Gather state:**
   - **Task list:** the plan or to-do state, with exact counts and pending items named.
   - **Git state** (only if the work happened inside a git project and you can run commands): `git status --short`, `git branch --show-current`, and the last commit made this session. Uncommitted work is easy to lose, so list it.
   - **Pages and documents published or shared:** title, link, one-line purpose.
   - **Background processes:** what is running, how to stop it.
   - **Real-world actions:** emails or messages sent, files generated, scheduled tasks created or changed, money or accounts touched.
   - **The user's binding words:** rulings, preferences, and corrections, quoted exactly with the gist. These steer the next chat more than any summary.
   - **Question ledger:** every question the user asked, marked Answered (with the one-line answer) or Open.
   - **Tried and ruled out:** approaches that failed or were rejected, and why.

5. **Stay inside this session.** Do not sweep the whole computer or search other chats.

6. **Save it** (see "Where to save").

7. **End your reply with the continuation message in one fenced code block**, and nothing after it.

## Visual transcription

Transcribe every image pasted this session into text, in full, inside the handoff. An image costs far more to carry than its transcription, and a transcription only helps if the next chat never needs the picture again. For each image capture:

- What kind of thing it is (email, terminal, dashboard, error, spreadsheet, chart, contract page, photo).
- Every number: counts, money, dates, times, percentages, versions, file sizes.
- Every proper noun: names, subjects, file names, paths, button labels, error codes.
- The text that carries meaning, word for word.
- Structure where structure is the point (columns, order, grouping).
- What the user was pointing at, and the answer.
- What it proved or disproved.

A data-bearing image never shrinks into prose that loses its figures. No images: write "none".

## Output template

```
# Session Handoff: <one-line title of what this session was about>

## Where it started
<2-3 sentences: what the user asked for, the framing and limits that came up>

## The user's binding words
- "<exact quote>": <what it rules, in a few words>
- ...or "none"

## Question ledger
- Answered: <question>: <one-line answer>
- Open: <question>: <what is needed to answer it>

## Decisions locked and what shipped
- <decision or change>: <why, and where it lives (full path)>

## Corrections made this session
- <what was said earlier and turned out wrong, and what replaced it>, or "none"

## Tried and ruled out
- <approach>: <why it failed or was rejected>, or "none"

## Visual context carried forward
### Image N: <what it was, in four words>
- Source: <where it came from, why it was pasted>
- Contents: <full transcription>
- What it established: <the conclusion>
...or "none"

## Key files for next session
- `<full path>`: <why the next chat reads it; mark the first two or three "read first">

## To-do state at wrap-up
- Done (N): <list or "none">
- In progress (N): <list or "none">
- Pending (N): <list or "none">

## Running state
- Git: <repo: branch, uncommitted files, last commit this session>, or "none"
- Background processes: <what they are, how to stop>, or "none"
- Scheduled tasks created or edited: <name and exact change>, or "none"
- Local servers and ports: <address>, or "none"
- Pages and documents: <title, link, purpose>, or "none"

## Real-world actions taken
- Emails or messages sent: <recipient and subject>, or "none"
- Files or documents generated: <path and who it is for>, or "none"
- Other outside actions: <describe>, or "none"

## How to confirm things still work
- <command or check>: <expected result>, or "none"

## Deferred
- <item>: <why it was pushed to later>, or "none"

## Session record
- Transcript: <full path to the .jsonl if this is Claude Code and you know it>, or "not available"
- Skills and connectors used: <list>, or "none"
- Links opened: <list>, or "none"
- Sub-agents run: <list>, or "none"

## Pick up here
<1-2 sentences: the single most likely next action>
```

## Where to save

- **Claude Code or Cowork (you can write files):** create `./handoffs/` in the current project folder if it does not exist, and save the handoff as `./handoffs/YYYY-MM-DD-<short-slug>.md`. The slug is 2 to 4 lowercase words with hyphens that carry information (for example `checkout-page-fix`). Use today's date. Also show the handoff in the chat.
- **Claude.ai with no file access:** put the whole handoff in the chat as one block the user can copy. Tell them to copy it, open a new chat, and paste it as the first message. Then give the continuation message below, with the "Read <file>" line replaced by "The handoff is pasted above this message".

## The continuation message

End your reply with this, as ONE fenced code block, filled in with real paths, and nothing after it. Never put it inside the saved file.

```
Pick up from my last session. Read <full path of the saved handoff> in full, then read the files it marks "read first". If any detail is unclear, search the old transcript at <transcript path, if known> before asking me. Before doing anything else, reply with three lines: what we were doing, where it stands, and the next step. Then wait for my go. Current task: <one-line "Pick up here">.
```

If no transcript path is known, drop that sentence.

## Rules

1. Never invent state. An empty section says "none". Do not drop a section.
2. Never drop a number or an exact ruling. If it shaped a decision, it is in the handoff.
3. Transcribe every image. Mentioning a screenshot without its contents fails the handoff.
4. Every question the user asked appears in the question ledger.
5. Use full paths for files. Where the chat supports links, make them clickable.
6. List background processes and uncommitted work. They vanish otherwise.
7. To-do counts are exact, read at the moment of the handoff.
8. No emojis, no hype, no retrospective. Terse and concrete.
9. Never write the handoff into the user's project instructions or memory files. That is a separate job.
10. Never delete, move, or overwrite the user's files to make room for the handoff.

## Mistakes to avoid

- Summarizing the last few turns and calling it a handoff.
- Writing from memory when the conversation or the transcript says otherwise.
- Paraphrasing the user's rulings instead of quoting them.
- Dropping questions that never got answered.
- Leaving out what failed, so the next chat tries it again.
- Putting anything after the continuation block.
- Leaving placeholder text like `<slug>` in the output.
