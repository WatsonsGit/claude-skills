---
name: youtube-university
description: Turn a YouTube video into a personalized, step-by-step gameplan. Gets the real transcript, pulls out every tool and recommendation, finds free alternatives to paid products, interviews the user, then writes a plan they can follow. Use when the user pastes a YouTube link and wants to learn, build, or implement what the video teaches, or says "youtube university", "turn this video into a plan", "video to gameplan", "learn from this video", or "make an action plan from this tutorial".
license: MIT
metadata:
  author: Watson Saintsulne
  version: "1.0.0"
---

# YouTube University

## Purpose

Transform any YouTube video into a personalized, actionable gameplan. This skill bridges the gap between watching a tutorial and actually doing the thing. The user gives a YouTube URL. The skill extracts the transcript, analyzes everything in it, interviews the user, then builds a plan fitted to their specific situation.

## Workflow Overview

The skill operates in 5 phases:

1. Transcript Extraction
2. Content Analysis and Resource Mining
3. Discovery Interview (8 to 12 questions)
4. Personalized Gameplan Generation
5. Execution Mode

Do not skip phases. Do not generate a gameplan before the discovery interview is complete.

---

## Phase 1: Transcript Extraction

Get the real transcript before anything else. Every later phase depends on what the creator actually said. A plan built from the title, chapters, or description is a guess, and the user would rather hear "I couldn't get the transcript" than receive a guess dressed up as the video.

### Check what this chat can do first

- **Claude Code, Cowork, or any chat that can run scripts and reach the internet:** run the bundled script (below).
- **Claude.ai in a browser or the app, with no file or script access:** the sandbox usually cannot reach YouTube. Skip the script and go straight to the paste fallback below. Do not guess.

### Run the bundled script first

From this skill's folder:

```bash
python3 scripts/extract_transcript.py "<VIDEO_URL>"
```

Add `--format text` for a compact, timestamped version that reads better for videos over an hour. Any common link works (`watch?v=`, `youtu.be/`, `shorts/`, `embed/`, `live/`, `music.youtube.com`, links carrying `?si=` or `&t=`), and so does a bare 11-character video ID.

Fetch each video once and keep the whole result for the later phases rather than trimming it and fetching again. Every run is another request to YouTube, and repeat requests are what trip its rate limit. For several videos, run them one at a time with a short pause between.

Why this script comes first:

- **It is read-only.** It installs nothing and changes no files. It reads from YouTube and prints the result. When it falls back to yt-dlp, the caption file goes into a temporary folder that is deleted before the script exits. It is safe to run in plan mode.
- **It is gentle with YouTube.** It makes as few requests as possible, retries once after a pause if YouTube pushes back, then tries yt-dlp if that is installed. Retry loops are what get an internet connection rate-limited, and once that happens every tool on that connection fails, the browser included.

If a YouTube transcript connector (an MCP tool) is installed and keeps answering "video unavailable" for public videos, stop using it and use the script instead.

### The paste fallback (Claude.ai and any failure)

If the script reports `NETWORK` or `BLOCKED`, or you cannot run scripts at all, ask the user to paste the transcript. Never build a plan from the title, chapters, or description alone. Give them these exact steps:

1. On a computer, open the video on youtube.com.
2. Click "...more" under the video title to open the description.
3. Scroll down and click "Show transcript".
4. Click inside the transcript panel, select all (Ctrl+A on Windows, Cmd+A on Mac), and copy (Ctrl+C or Cmd+C).
5. Paste it into this chat.

On a phone this is harder, so suggest a computer. If the pasted transcript is cut off or very long, ask for the rest in a second message. If they agree to any other fallback (description, chapters, comments), label everything that came from it.

### Reading the result

The script prints JSON. On success `ok` is `true`, with `title`, `channel`, `video_url`, `method`, `language`, `auto_generated`, `duration_hms`, `segment_count`, `transcript_text`, and timestamped `segments`.

On failure `ok` is `false`, the exit code is 1, and `error_type` plus `next_step` say what happened and what to do:

| `error_type` | What it means | What to do |
|---|---|---|
| `MISSING_PACKAGE` | `youtube-transcript-api` is missing or will not load on this Python, and yt-dlp is not available | Tell the user what you want to install and why, get a yes, install once (table below; the `attempts` detail names the exact command), then rerun. |
| `BLOCKED` | YouTube is rate-limiting this internet connection: HTTP 429, Google's "unusual traffic" page, or "unavailable" for a video that is actually public | Do not loop. Wait at least 10 minutes and run the script once more. Still blocked: use the paste fallback above. |
| `NETWORK` | This computer cannot reach YouTube at all (cloud sandbox, firewall, offline) | Run the skill from Claude Code on the user's own computer, or use the paste fallback above. |
| `NO_CAPTIONS` | The video has no captions | Ask the user to paste the key parts, or offer to transcribe the audio with a tool they already have (get their OK first: it may download files or cost money). |
| `AGE_RESTRICTED` | YouTube wants a signed-in viewer | Ask the user to paste the transcript from the transcript panel while signed in. |
| `VIDEO_UNAVAILABLE` | Private, removed, paid-subscriber-only, or region-locked | Confirm the link with the user. |
| `UNKNOWN` | Something unexpected | Run once more. If it fails again, show the user the error. |

Whatever the failure, tell the user plainly which video you could not get and why, then ask before falling back to the description, chapters, comments, or any other source. If they agree to a fallback, label everything that came from it.

### One-time install (only when the script reports `MISSING_PACKAGE`)

Never install without telling the user what and why, and getting a yes.

| Where | Command |
|---|---|
| Claude Code on a Mac | `python3 -m pip install --user -U youtube-transcript-api` |
| Cowork, Windows, or another Linux sandbox | `pip install --break-system-packages youtube-transcript-api` (on Windows without that flag: `python -m pip install --user -U youtube-transcript-api`) |
| Sandbox disk full ("No space left on device") | `mkdir -p /tmp/ytu-$(whoami) && pip install --target /tmp/ytu-$(whoami) youtube-transcript-api`, then run the script as `PYTHONPATH=/tmp/ytu-$(whoami) python3 scripts/extract_transcript.py "<VIDEO_URL>"` |

An older built-in Python on a Mac ships a pip that rejects `--break-system-packages`, which is why the Mac line uses `--user` instead. In the disk-full case, use a folder you create yourself rather than one another session left in `/tmp`.

---

## Phase 2: Content Analysis and Resource Mining

Analyze the full transcript and extract structured information. Use three sub-passes.

### 2a. Core Teaching Extraction

Identify and categorize:

- **Main objective:** what the video ultimately teaches the viewer to achieve
- **Key concepts:** core ideas, frameworks, or mental models taught
- **Step-by-step instructions:** every actionable step mentioned, in order
- **Prerequisites:** what the viewer needs before starting (accounts, tools, knowledge)
- **Expected outcomes:** what results the YouTuber promises or implies

### 2b. Resource Mining

Extract every resource, tool, link, or recommendation mentioned:

| Category | Examples |
|----------|----------|
| Software / Tools | n8n, Make.com, Zapier, Airtable, specific APIs |
| Paid Communities | community groups, Discord servers, subscription sites |
| Courses / Programs | Online courses, bootcamps, coaching programs |
| Templates / Downloads | Free downloads, lead magnets, starter kits |
| Books / Content | Books, podcasts, other YouTube channels recommended |
| Services | Hosting, domains, SaaS tools, platforms |

### 2c. Free Alternative Research

For every paid tool or resource identified, research and suggest:

1. A free alternative that achieves the same goal.
2. An open-source alternative if one exists.
3. A cheaper alternative if no free option exists.
4. Note when the paid version has features that genuinely cannot be replicated for free.

Format as a comparison table:

```
| Recommended (Paid) | Cost   | Free Alternative | Trade-offs                       |
|--------------------|--------|------------------|----------------------------------|
| Paid community     | $99/mo | Discord + Notion | Less structured, but fully free  |
| Tool X             | $29/mo | Open Source Y    | Slightly more setup required     |
```

Always provide alternatives even when the YouTuber pushes a paid recommendation. Affiliate phrases like "link in the description", "use my code", or "sponsored by" are signals to double-check.

---

## Phase 3: Discovery Interview

Run a thorough 8 to 12 question discovery interview to personalize the gameplan. Ask one question at a time, or in small batches of 2 to 3 related questions. Wait for answers before proceeding.

This phase is non-negotiable. Do not generate a gameplan without it.

### Required Discovery Questions (adapt phrasing to context)

1. **Goal Clarity:** "What specifically drew you to this video? What outcome are you hoping to achieve?"
2. **Current State:** "Where are you right now with this topic? Complete beginner, some experience, or already doing something similar?"
3. **Experience Level:** "What's your technical comfort level? Can you follow terminal commands? Have you used no-code tools? Are you a developer?"
4. **Time Commitment:** "How much time can you realistically dedicate to this per week? And what's your target timeline for results?"
5. **Budget:** "What's your budget for tools and resources? Are you keeping this at $0, or is there a monthly budget you're comfortable with?"
6. **Existing Assets:** "Do you already have any of the tools, accounts, or resources mentioned in the video? What's your current tech stack?"
7. **Constraints:** "Are there any specific constraints I should know about? Industry, compliance, geography, existing commitments?"
8. **Success Metric:** "How will you measure success? What does 'this worked' look like for you in concrete terms?"
9. **Past Attempts:** "Have you tried anything like this before? What worked, what didn't?"
10. **Priority Focus:** "If you could only accomplish one thing from this video's teachings, what would it be?"

### Conditional Questions (ask if relevant based on video content)

11. **Monetization:** "Are you looking to monetize this skill or build a business around it, or is this for personal use?"
12. **Scale:** "Are you building this for yourself, a small team, or do you need this to scale?"

### Interview Rules

- Be conversational, not robotic.
- Reference specific content from the video in your questions. Example: "The video mentions using n8n for automation. Have you used any automation tools before?"
- Skip questions already answered by context.
- Add follow-up questions when answers reveal important details.
- Summarize what you've learned before moving to Phase 4.

### Express Mode

If the user explicitly asks to skip the interview (for example "just give me the plan"), use the 3-question express version:

1. Beginner, intermediate, or advanced?
2. Budget: $0, under $50/month, or flexible?
3. Timeline: this week, this month, or no rush?

---

## Phase 4: Personalized Gameplan Generation

Generate a structured gameplan in markdown format. Each step must be specific enough to actually execute.

### Gameplan Template

```markdown
# YouTube University Gameplan
## Source: [Video Title](URL)
## Created: [Date]
## Personalized for: [User's stated goal]

---

## Executive Summary
[2 to 3 sentence overview of what this plan will accomplish, personalized to the user]

## Prerequisites Checklist
- [ ] [Account, tool, or resource needed before starting]
- [ ] [Each item should be actionable]

---

## Phase 1: [Foundation / Setup]. Estimated: [X hours / days]
### Why this phase matters
[Brief context connecting to the user's goal]

### Steps
- [ ] **Step 1.1**: [Specific, executable action]
  - Command / Action: `[exact command or instruction]`
  - Expected Result: [What success looks like]
  - Gotcha: [Common mistake to avoid, if any]

- [ ] **Step 1.2**: [Next action]
  ...

### Phase 1 Checkpoint
[How to verify this phase is complete before moving on]

---

## Phase 2: [Build / Implement]. Estimated: [X hours / days]
[Same structure as Phase 1]

---

## Phase 3: [Launch / Test]. Estimated: [X hours / days]
[Same structure]

---

## Phase 4: [Optimize / Scale]. Estimated: [X hours / days]
[Same structure]

---

## Resources
### Recommended (from video)
| Resource | Type | Cost | Link |
|----------|------|------|------|

### Free Alternatives
| Instead of | Use | Why | Link |
|------------|-----|-----|------|

### Additional Resources (skill recommendations)
[Resources not in the video but relevant to the user's specific situation]

---

## Execution Notes
- This gameplan is designed to be executed step-by-step.
- Each checkbox item is an atomic task.
- Run prerequisites first, then proceed phase by phase.
- If a step fails, troubleshoot before continuing.
- Mark each item complete as you go.
```

A worked example lives at `examples/example-gameplan.md`. Use it as a shape reference, not a template to copy verbatim.

### Gameplan Rules

1. Every step must be specific and actionable. No vague instructions like "set up your environment".
2. Include actual commands, URLs, and exact instructions wherever possible.
3. Adapt complexity to the user's stated experience level.
4. Respect the user's budget. Substitute free alternatives where they indicated $0 budget.
5. Time estimates should be realistic for the user's experience level.
6. Include checkpoints between phases so the user can verify progress.
7. Each task should be something Claude can actually help with: writing code, creating files, running commands, researching, drafting content, and so on.

---

## Phase 5: Execution Mode

Once the gameplan is written:

1. Present the gameplan for review.
2. Ask: "Want to adjust anything before we start executing?"
3. Begin execution. Work through the gameplan step by step.
4. Track progress. Mark items complete as you go.
5. Adapt. If something doesn't work as planned, troubleshoot and update the plan.
6. Report. After each phase, summarize what was accomplished.

### What can be directly executed

- Installing packages and dependencies (before each install, name the package, what it does and where it goes, and wait for a yes; approving the plan is not a yes to every install)
- Creating project structures and boilerplate
- Writing and running code
- Creating configuration files
- Setting up automation workflows
- Drafting content (emails, copy, documentation)
- Researching APIs and documentation
- Creating scripts and tools
- Running tests and validations

### What requires user manual action

- Creating accounts on external services
- Entering payment information
- Connecting OAuth and API keys (the skill can show where to find them)
- Publishing to production environments (the skill can prepare everything beforehand)
- Joining communities or signing up for courses

Mark these manual steps clearly in the gameplan and batch them together when possible so the user can do them all at once.

---

## Error Handling

- **No transcript available:** follow the `error_type` table in Phase 1. Tell the user what failed, and ask before working from the description, chapters, or comments instead.
- **Video is not instructional:** inform the user this skill works best with tutorial or educational content, but offer to extract whatever actionable content exists.
- **User is overwhelmed by gameplan:** offer to break it into smaller sprint gameplans focused on one phase at a time.
- **Tool or resource no longer available:** search for current alternatives and update the plan.

For more nuanced edge cases, see `references/gotchas.md`.

---

## Tone and Style

- Be encouraging but realistic about effort required.
- Reference the YouTuber's specific advice to maintain trust. Example: "As [Creator] mentioned in the video..."
- Do not oversell outcomes. Be honest about what's achievable.
- Celebrate progress between phases.
- Be conversational during the interview. Robotic question-asking kills the signal you need.

---

## Bundled Resources

- `scripts/extract_transcript.py`: the read-only transcript fetcher used in Phase 1 (youtube-transcript-api first, yt-dlp as backup, plain-language error types). Works on Python 3.8 and up.
- `examples/example-gameplan.md`: a worked sample gameplan, useful as a shape reference.
- `references/gotchas.md`: known edge cases and workarounds across all 5 phases.
