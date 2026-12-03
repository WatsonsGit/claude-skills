---
name: fresh-brand
description: Create a brand board for any business, researched from its industry and delivered as one HTML page with palette, fonts, a signature motif, a sample homepage hero and a sample Instagram post. Use when the user asks to create a brand, design a visual identity, make a brand board, pick brand colors and fonts, or brand a new gym, bakery, coaching practice, app or client business. Starts from the business's existing logo, colors or site when it has them.
license: MIT
metadata:
  author: Watson Saintsulne
  version: "1.0.0"
---

# Fresh Brand

Make a brand board for a specific business. A gym should look like a great gym. A bakery should look like a great bakery. The look comes from the industry, the audience and what the business already has, never from a default template.

## When to use this skill

Use it when the user wants a new visual identity, a rebrand direction, or colors and fonts for a site, app or social page. Do not use it to build the full website (that comes after approval), to write a logo from scratch as final artwork, or to restyle something that already has a brand the user wants kept.

## The method, in order

### Step 1: Ask three quick questions

Ask in one message, then wait:
1. What is the business, and who is the customer? (One or two sentences.)
2. Does it already have a logo, brand colors, a website or social page? Ask for a link, a file, or the hex codes.
3. Any words it should feel like, or looks you love or hate?

If the user already told you this, skip the questions and say what you understood.

### Step 2: Start from what exists

If the business has a logo, colors or a site, begin there.
- Read the site or look at the logo and pull out the real colors (hex codes) and fonts in use.
- Keep what works. Fix only what hurts: low contrast, too many colors, clashing fonts.
- Say plainly what you kept and what you changed, and why.

If nothing exists, go to Step 3 with a clean start.

### Step 3: Research the niche

Do this before choosing a single color. Use web search (and fetch the pages that matter). If a Firecrawl, Exa, Tavily or Brave search tool is connected, use it. If not, use the built-in web search and web fetch. If no search is available at all, say so, and base the work on the user's own examples.

Look at the category leaders and the best local or independent players. Note:
- **What the strongest brands in this industry do:** colors, photography style, type style, tone of voice.
- **What this audience trusts:** a physio clinic audience trusts calm and clarity; a street-food audience trusts energy and honesty.
- **Three to five patterns worth borrowing**, each with the source link.
- **Two patterns to avoid** (overused clichés, things that signal "cheap" or "cold" to this audience), each with the source link.

Keep the research short: a bulleted list with links, readable in one minute. Never invent a source. If you could not verify something, label it as a guess.

### Step 4: Show ONE direction as a brand board

Create a single self-contained HTML page (`<business-slug>-brand-board.html`). One direction only. Do not show three options and make the user choose; make a confident recommendation.

The board must contain:
1. **Palette** with hex codes and the job of each color. Five to six colors maximum: a main color, a support color, a background, a text color, a surface color, and one highlight for buttons or alerts. Write the job beside each swatch ("buttons and links", "page background", "body text").
2. **Fonts**: two or three Google Fonts, each with its job (headlines, body, labels) and a live sample line. Include the `<link>` tag so it renders.
3. **One signature motif**: a single repeatable visual idea, drawn in inline SVG or CSS. Examples: a rounded arch, a thick underline stroke, a stitched border, a dot grid, a wave edge. One motif, used with restraint.
4. **A sample homepage hero**: headline, one line of support, a button, and where the photo goes. Use the real palette and fonts. Write real headline copy for this business, not "Lorem ipsum".
5. **A sample Instagram post** at 1080 x 1080 proportions, in the same system, with real copy.
6. **A "why this fits your audience" note**: three to five sentences tying the choices to the research. Cite the patterns from Step 3.
7. **The research list** (borrowed patterns, patterns avoided, links) at the bottom.

Use clean semantic HTML, CSS variables for every color, a system-font fallback for every Google Font, and a layout that works at phone width. Keep the file under 500 KB.

### Step 5: Iterate, then ask for the yes

Ask: "Does this feel like your business? I can adjust the colors, swap a font, or change the motif." Fix what they point at.

Show a **second direction only if the user asks for one.** When they do, make it truly different (different color family, different type personality), not a tint of the first.

### Step 6: Build real pages only after a clear yes

Do not start the website, app screens or full social kit until the user says yes to the board. Once they do, build to the board exactly. For build quality, use any frontend design skill that is available. Keep a `brand.css` with the colors and fonts as variables so every page shares one source.

## Delivering the board

- **Claude.ai:** publish the HTML as an artifact so it appears in the chat.
- **Claude Cowork or Claude Code:** save the file in the user's working folder and give the link or the full path in plain words.

## Contrast checklist (run on every board)

Readable text is the first job of a brand. Check each pair:
- [ ] Body text on its background: at least 4.5 to 1 contrast. Dark text on a light page is the safe default.
- [ ] Large headlines (24px and up) on their background: at least 3 to 1.
- [ ] Button text on the button color: at least 4.5 to 1.
- [ ] Text over photos has a solid or darkened layer behind it, never bare text on a busy picture.
- [ ] The highlight color is never used for small text on a white or tinted background.
- [ ] Light gray text on white is not allowed. If the gray is lighter than `#767676` on white, darken it.
- [ ] Colors still work for people with color blindness: never use red versus green alone to carry meaning.

If a pair fails, change the text color first, then the background, and leave the main brand color alone where you can.

## Avoid generic AI looks

Cut anything that looks like it came out of a template machine:
- [ ] No purple-to-blue gradient backgrounds.
- [ ] No wall of emoji used as icons.
- [ ] No row of three identical cards with soft glowing borders as the whole page.
- [ ] No stock "rocket, lightbulb, handshake" imagery.
- [ ] No default font stack pairing (a plain system sans for everything) unless the brand is meant to look plain.
- [ ] No more than two font families plus one optional accent face.
- [ ] No more than one signature motif.
- [ ] Copy is specific to this business. A headline that could fit any company fits none.
- [ ] The palette has a point of view. If it could sit on any business's site, push it further toward the audience.

## Quick palette sanity test

Before showing the board, squint at it. You should see one dominant color, one support color, and one small pop. If you see five colors of equal weight, remove two. Then say the brand in three words. If you cannot, the direction is not clear enough yet.

## Tone of voice (one short line on the board)

Add a one-line voice note under the palette: how the brand talks. Example: "Warm and direct, short sentences, never salesy." Write the hero and Instagram copy in that voice so the board feels real, not decorative.

## When the user has no time

If the user only wants a fast answer, still do Steps 2 to 4, but keep the research list to three bullets. Never skip the research entirely: the "why this fits your audience" note depends on it.

## Example asks

- "Create a brand for a new yoga studio for busy parents."
- "Design a visual identity for my bakery. We already have a logo, here it is."
- "I coach first-time managers. Give me a brand board for my coaching site."
- "Brand direction for a budgeting app aimed at college students."
