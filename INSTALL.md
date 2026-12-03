# Install a skill in 2 minutes

Pick the way you use Claude. Most people want **Option 1**.

---

## Option 1: Claude.ai, the Claude app, or Cowork

Works on every plan, the free one included.

**Step 1. Download the ZIP.**
Click the download link for the skill you want. A file like `youtube-university.zip` lands in your Downloads folder.
- **Do not unzip it.** Claude wants the ZIP itself.
- On a Mac, Safari sometimes unzips files for you and leaves a folder instead. If that happens, right-click the folder, choose **Compress**, and use the new ZIP.

**Step 2. Turn on code execution (one time only).**
Go to [claude.ai/settings/capabilities](https://claude.ai/settings/capabilities). Turn on **Code execution and file creation**. On some accounts it is called **Create and edit files**.
- You'll see: the switch turns on.
- Why: skills run inside this feature. Without it, the Skills page stays hidden or grayed out.

**Step 3. Open your Skills page.**
Go to [claude.ai/customize/skills](https://claude.ai/customize/skills), or click **Customize**, then **Skills**.

**Step 4. Upload the ZIP.**
Click the **+** button, then **+ Create skill**, then **Upload a skill**. Pick the ZIP from your Downloads folder.
- Success: the skill shows up in your list with its switch turned on.

**Step 5. Use it.**
Start a **new chat** and say one of the "Try saying" phrases from the skill's page. Claude picks the skill up on its own.

Skills you add here also work in Cowork and in the Claude desktop app. They also load in Claude Code when you sign in with the same account (Claude Code version 2.1.273 or later).

---

## Option 2: Claude Code

**Fastest: one line** (Claude Code 2.1.275 or later). Type this inside Claude Code:

```
/plugin install all-skills --marketplace WatsonsGit/claude-skills
```

Want just one? Swap `all-skills` for its name, for example `/plugin install youtube-university --marketplace WatsonsGit/claude-skills`.

**Older Claude Code:** add the collection first, then install, one line at a time:

```
/plugin marketplace add WatsonsGit/claude-skills
```

```
/plugin install all-skills@watson-skills
```

**By hand:** unzip the skill and move the folder into your skills folder.
- Mac or Linux: `~/.claude/skills/` (so you end up with `~/.claude/skills/youtube-university/SKILL.md`)
- Windows: `%USERPROFILE%\.claude\skills\`

Then start a new Claude Code session.

---

## Something not working?

| What you see | What to do |
|---|---|
| No Skills page, or it is grayed out | Step 2 is off. Turn on code execution and refresh the page. |
| "Upload failed" | Upload the ZIP, not a folder. If your Mac unzipped it, right-click the folder and choose Compress. |
| Claude ignores the skill | Check its switch is on in Customize, Skills. Start a new chat. Name it outright: "Use the Simplify skill on that." |
| YouTube University can't get a transcript | Normal in Claude.ai, which can't reach YouTube. Claude will ask you to paste the transcript and show you how. |
| Speed Doctor can't see your screen | Normal in Claude.ai. Paste a screenshot and Claude guides you click by click. |

## Is it safe?

A skill is a set of written instructions for Claude. You can read every word before you install it: open the skill's folder on GitHub and click `SKILL.md`. None of these skills asks for a password or sends your data anywhere. None installs software without asking you first. Only YouTube University includes a small helper program, and you can read that too.

Good habit for any skill from anyone: read it before you install it.
