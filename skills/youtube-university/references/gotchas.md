# YouTube University: Known Gotchas and Workarounds

## Transcript Extraction

### YouTube rate limits (HTTP 429, Google's "Sorry... unusual traffic" page)
- YouTube rate-limits an internet connection, not a program. Once it happens, the script, yt-dlp, and even a browser's transcript panel on that same connection can all fail together.
- The usual trigger is a burst: retry loops, several videos fetched back to back, or many yt-dlp attempts in a row.
- It is temporary. YouTube rate limits clear on their own, often within a few hours and sometimes in minutes.
- **Workaround:** run the script once, wait at least 10 minutes if it reports `BLOCKED`, then run it once more. For several videos, fetch them one at a time with a short pause between. Never loop. If it is still blocked, ask the user to paste the transcript (steps are in SKILL.md, Phase 1).

### Claude.ai and other sandboxes
- Claude.ai in a browser usually cannot reach YouTube, and many cloud sandboxes cannot either. The script reports `NETWORK` or `BLOCKED`.
- **Workaround:** ask the user to paste the transcript: open the video on a computer, click "...more" under the title, click "Show transcript", select all, copy, paste. Never build a plan from the title or description alone.

### Transcript connectors that fail
- Some third-party YouTube transcript connectors answer "Video unavailable" for every public video. If one fails once or twice, stop using it and use `scripts/extract_transcript.py` or the paste fallback.

### Plan mode in Claude Code
- The script is read-only (it prints, it does not write or install), so it is fine to run in plan mode.
- Only the one-time package install changes the computer. If the package is missing in plan mode, ask the user to approve the install or to leave plan mode.

### Python and pip on a Mac
- `python3` on a Mac is often Apple's built-in Python 3.9. Its pip is too old for `--break-system-packages`, so `pip install ... --break-system-packages` fails there. Use `python3 -m pip install --user -U youtube-transcript-api`.
- It also prints a harmless `NotOpenSSLWarning`. The script hides it so the output stays clean JSON.

### Age-restricted videos
- The `youtube-transcript-api` cannot fetch transcripts from age-restricted videos.
- **Workaround:** ask the user to paste key sections manually or provide a summary.

### Auto-generated vs. manual captions
- Auto-generated captions often mangle technical jargon, product names, and URLs.
- **Workaround:** when extracting resources or URLs from a transcript, verify them with a web search before including them in the gameplan.

### Non-English videos
- The script tries English first, then falls back to any available language.
- For non-English videos, transcript quality varies significantly.
- **Workaround:** note to the user that non-English transcripts may need manual review.

### Very long videos (2+ hours)
- Transcripts can be very large and may hit context limits.
- **Workaround:** process in chunks. Extract key chapters or sections first, then deep-dive into each.

## Content Analysis

### Affiliate links and biased recommendations
- YouTubers often recommend products they have affiliate deals with.
- Always provide alternatives regardless, and note when a recommendation may be affiliate-driven.
- Look for phrases like "link in the description", "use my code", or "sponsored by".

### Outdated information
- Videos may recommend tools or versions that no longer exist or have changed significantly.
- Always verify current availability and pricing of recommended tools before including them in the gameplan.
- Use web search to check whether tools are still active and what current pricing looks like.

### Vague instructions
- Some YouTubers give high-level advice without specific steps.
- **Workaround:** fill in the specific implementation details based on current best practices.
- Flag to the user: "The video was high-level here, so I've added specific implementation steps based on current best practices."

## Interview Phase

### User doesn't know their experience level
- Some users struggle to self-assess.
- **Workaround:** ask about specific tools or tasks ("Have you ever used a terminal?") rather than abstract levels.

### User wants to skip the interview
- If the user says "just give me the plan", drop to the 3-question express version:
  1. Beginner, intermediate, or advanced?
  2. Budget: $0, under $50/month, or flexible?
  3. Timeline: this week, this month, or no rush?

## Gameplan Execution

### Steps requiring accounts or signups
- The skill cannot create accounts on behalf of the user.
- Always clearly mark steps that require manual action vs. steps that can be executed automatically.
- Batch manual steps together when possible so the user can do them all at once.

### API keys and secrets
- Never store or expose API keys in the gameplan.
- Use environment variable references like `$YOUR_API_KEY`.
- Guide the user on where to find keys, but don't handle the keys directly.
