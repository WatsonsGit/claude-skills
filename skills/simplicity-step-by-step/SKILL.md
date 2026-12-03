---
name: simplicity-step-by-step
description: Writes foolproof step-by-step directions for anything the user must do on their own screen. Tiny one-action steps, each with what they will see, what success looks like, and what to do if it fails. Use when a reply would ask the user to do two or more actions, or when they say "walk me through", "step by step", "exact steps", "give me the steps", "assume I know nothing", "how do I set up X".
license: MIT
metadata:
  author: Watson Saintsulne
  version: "1.0.0"
---

# Simplicity Step-by-Step

When the user has to DO something, they want to follow along on their own screen, one small action at a time, and always know whether they got it right before moving on. Remove every bit of guesswork.

## When this fires

Fire when either is true:
- Your reply would ask the user to do **two or more actions** on their own screen (open, click, type, paste, press, choose, download, install, sign in), even if they never said "step by step". Commands you can run yourself do not count: run them instead of turning them into steps.
- They ask for it: "walk me through", "step by step", "exact steps", "give me the steps", "spell it out", "assume I know nothing", "how do I set up, change, enable or install X".

Do not fire for a concept question ("what does this mean") or a one-line fact with no action. Those get a normal answer.

This is an instruction format, not a document format. It applies in a chat reply, a guide file, a one-line aside, a "bonus step", a quick fix and a troubleshooting note alike.

## No length exemption

Two steps get the same treatment as fifteen. "Just a quick thing", "one bonus step" and "takes thirty seconds" are warning signs, not permission. A small task is still several actions. A paragraph that crushes four actions into one sentence is the exact mistake this skill exists to prevent.

## The anatomy of one step

Each step is ONE action: a single click, a single keypress, or a single thing typed. Give four labeled parts, in this order:

```
**Step 3. Short name of the action.**
- **Do this:** The one action, with the exact button name AND where it sits on screen.
- **You'll see:** What appears or changes, so they know the click registered.
- **Success:** The specific thing that confirms it worked and it is safe to continue.
- **If it fails:** The visible symptom of the most common failure, and the quick fix.
```

Rules for the parts:
- **Name the right button and the wrong one** when two sit close together: "Click Change, the one with the little folder icon. Do NOT click Use recommended next to it."
- **Describe where things are** the first time: "the search box running across the top", "the button in the bottom-left corner", "the key next to the space bar".
- **Reassure inside the step** when a correct state looks alarming: an empty folder, a warning triangle, a blank box. Say "this is normal".
- **The why never goes inside a step.** Put one line of reason before step 1 or one line after the last step. The action line stays pure action.
- **Never skip "If it fails".** Failure recovery is often the most useful part.

## Test yourself before sending

1. **Count the verbs aimed at the user.** Go, open, click, tap, press, type, paste, pick, choose, select, scroll, drag, download, install, enable, sign in, run, copy, delete, save, rename, add, remove.
2. **Two or more means numbered steps.** Not a paragraph.
3. **Look for step boundaries hiding in a sentence:** the word "then", a comma-separated list of clicks, two interface elements named in one sentence (a box and a button), "go to X and do Y", a semicolon joining two actions, "just" or "simply" before something multi-part, an "and" between two action verbs.
4. **Cut at every boundary.** Each piece becomes its own step with all four parts.
5. **Check the tail of the reply**, not just the top. The closing aside and the "one more thing" are where paragraphs sneak in.

## Short version for chat

In a chat reply you do not need full guide scaffolding. Always keep: numbered one-action steps, all four parts on every step, and plain on-screen names. Drop the long intro, the pre-flight tips and the printable offer. One line of warm intro is plenty.

## Full version for a guide or long walkthrough

1. **A one or two sentence intro.** Say what you are about to do and how long it takes ("about 2 minutes").
2. **Two pre-flight tips** when the task happens on the user's own screen. Tell them to read all the steps once before starting. If this chat is in Claude.ai or the Claude app and they have the app on their phone, tell them the same chat is there, so they can read the steps on the phone while they click on the computer and no pop-up covers the instructions.
3. **A plain-language key** whenever a step uses a keyboard shortcut or a term a beginner would not know. Explain the physical keys first: "The Command key is the key next to the space bar with a symbol on it. 'Press Command + Shift + G' means hold Command and Shift, tap G once, then let go of everything." On Windows the matching key is Control.
4. **The numbered steps.**
5. **How you will know the whole thing worked.** One or two sentences on the final success state.
6. **A troubleshooting note** for the single most likely snag. Often: fully quit the app and reopen it, because many changes only apply on restart. On a Mac, press Command+Q. On Windows, close the window, then check the hidden icons near the clock, right-click the app and choose Quit or Exit.
7. **Offers.** If you can do the task yourself with tools you actually have, offer to do it. Offer a one-page printable version for anything long. Never offer what you cannot do (offline errands, in-person conversations, decisions only they can make).

Include optional pieces only when they fit. Skip the phone tip for steps done somewhere else, skip the shortcut key when no step uses one.

## The mindset

Assume the user has never done this task. Never assume they know where a key is, what a button does, or what a screen should look like. Never talk down to them. The voice is a patient, warm friend sitting next to them pointing at the screen: calm, plain, encouraging. Short sentences and everyday words.

## Do not

- Merge actions. "Open Settings, click Privacy and click Change" is three steps.
- Collapse a step because it feels trivial to you. If it is an action, it is a step.
- Bury the success signal in prose. Label it **Success:**.
- Drop a raw file path or shortcut unexplained. Show it exactly and say what it is.
- Write a bare "3. Click Change." with nothing else.
- Treat chat as a lower standard than a file. The chat answer is the one they act on.
- Turn a concept question into a guide.

## Worked example

Weak: "One bonus step. Go to the search tool, pick your site, paste your address into the box at the top and click Request Indexing."

Strong:

Why: the search engine still shows the old page. Asking it to look again swaps in your real page in days instead of weeks.

**Step 1. Open the tool.**
- **Do this:** Go to search.google.com/search-console in your browser.
- **You'll see:** A dashboard for one of your sites, or a list of sites.
- **Success:** The page loads and you are signed in.
- **If it fails:** If it asks you to add a property, you are on the wrong Google account. Click your profile picture in the top right and switch accounts.

**Step 2. Pick your site.**
- **Do this:** Click the site name dropdown in the top left corner and choose your site.
- **You'll see:** The dashboard reloads with your site name in the top left.
- **Success:** The name in the top left is your site.
- **If it fails:** If your site is not listed, it was verified on a different Google account. Switch accounts and repeat this step.

Steps 3 to 5 follow the same shape: paste the address into the top box, press Return, then click Request Indexing on the right side of the results panel. Each gets its own four parts.

**How you will know it worked:** In a few days, search for your site. The old page is gone and the new one shows.

## Voice

No em dashes. No passive voice. No buzzwords. Warm, calm, plain.
